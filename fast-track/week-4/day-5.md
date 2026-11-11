# Week 4, Day 5: Complete AWS Resource Reporter

**Goal**: Build a production-ready AWS resource reporting tool combining everything learned.

---

## The Final Project

We'll build a CLI tool that:
- Scans EC2 instances across regions
- Inventories S3 buckets
- Generates reports in multiple formats
- Handles errors gracefully
- Uses proper configuration

---

## Exercise 1: Project Structure

Create this structure in `week-4/project/aws_reporter/`:

```
aws_reporter/
├── aws_reporter/
│   ├── __init__.py
│   ├── cli.py
│   ├── config.py
│   ├── ec2.py
│   ├── s3.py
│   ├── reports.py
│   └── utils.py
├── tests/
│   └── test_utils.py
├── pyproject.toml
├── requirements.txt
└── README.md
```

---

## Exercise 2: Core Modules

**`aws_reporter/__init__.py`**:
```python
"""AWS Resource Reporter - Scan and report on AWS resources."""

__version__ = "1.0.0"
```

**`aws_reporter/config.py`**:
```python
"""Configuration management."""

import os
from pathlib import Path
from dataclasses import dataclass
from typing import List, Optional

@dataclass
class Config:
    """Application configuration."""
    
    # AWS settings
    regions: List[str] = None
    profile: Optional[str] = None
    
    # Report settings
    output_dir: Path = Path("reports")
    output_format: str = "csv"  # csv, json, html
    
    # Scan settings
    include_terminated: bool = False
    parallel_regions: bool = True
    
    def __post_init__(self):
        if self.regions is None:
            self.regions = ["us-east-1"]
        self.output_dir = Path(self.output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    @classmethod
    def from_env(cls):
        """Create config from environment variables."""
        regions = os.getenv("AWS_REGIONS", "us-east-1").split(",")
        return cls(
            regions=[r.strip() for r in regions],
            profile=os.getenv("AWS_PROFILE"),
            output_dir=Path(os.getenv("OUTPUT_DIR", "reports")),
            output_format=os.getenv("OUTPUT_FORMAT", "csv"),
        )
```

**`aws_reporter/utils.py`**:
```python
"""Utility functions."""

from datetime import datetime

def format_size(bytes: int) -> str:
    """Format bytes as human-readable string."""
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if bytes < 1024:
            return f"{bytes:.2f} {unit}"
        bytes /= 1024
    return f"{bytes:.2f} PB"

def format_timestamp(dt: datetime) -> str:
    """Format datetime for reports."""
    if dt is None:
        return ""
    return dt.strftime("%Y-%m-%d %H:%M:%S")

def safe_get(d: dict, *keys, default=None):
    """Safely get nested dictionary value."""
    for key in keys:
        if isinstance(d, dict):
            d = d.get(key)
        else:
            return default
        if d is None:
            return default
    return d
```

**`aws_reporter/ec2.py`**:
```python
"""EC2 resource scanning."""

import boto3
from botocore.exceptions import ClientError
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Dict, Optional
from .utils import safe_get

class EC2Scanner:
    """Scan EC2 instances across regions."""
    
    def __init__(self, profile: Optional[str] = None):
        self.session = boto3.Session(profile_name=profile)
    
    def scan_region(self, region: str) -> Dict:
        """Scan a single region for EC2 instances."""
        try:
            ec2 = self.session.client("ec2", region_name=region)
            instances = []
            
            paginator = ec2.get_paginator("describe_instances")
            for page in paginator.paginate():
                for reservation in page["Reservations"]:
                    for instance in reservation["Instances"]:
                        instances.append(self._parse_instance(instance, region))
            
            return {
                "region": region,
                "success": True,
                "instances": instances,
                "count": len(instances)
            }
        except ClientError as e:
            return {
                "region": region,
                "success": False,
                "error": str(e),
                "instances": [],
                "count": 0
            }
    
    def _parse_instance(self, instance: dict, region: str) -> dict:
        """Parse instance data into clean dictionary."""
        tags = {t["Key"]: t["Value"] for t in instance.get("Tags", [])}
        
        return {
            "instance_id": instance["InstanceId"],
            "name": tags.get("Name", ""),
            "type": instance["InstanceType"],
            "state": instance["State"]["Name"],
            "region": region,
            "az": instance["Placement"]["AvailabilityZone"],
            "private_ip": instance.get("PrivateIpAddress", ""),
            "public_ip": instance.get("PublicIpAddress", ""),
            "launch_time": instance["LaunchTime"],
            "vpc_id": instance.get("VpcId", ""),
            "environment": tags.get("Environment", tags.get("Env", "")),
            "owner": tags.get("Owner", ""),
        }
    
    def scan_regions(self, regions: List[str], parallel: bool = True) -> List[Dict]:
        """Scan multiple regions."""
        results = []
        
        if parallel:
            with ThreadPoolExecutor(max_workers=10) as executor:
                futures = {
                    executor.submit(self.scan_region, region): region
                    for region in regions
                }
                for future in as_completed(futures):
                    results.append(future.result())
        else:
            for region in regions:
                results.append(self.scan_region(region))
        
        return sorted(results, key=lambda x: x["region"])
    
    def get_all_instances(self, regions: List[str], parallel: bool = True) -> List[Dict]:
        """Get flat list of all instances across regions."""
        results = self.scan_regions(regions, parallel)
        instances = []
        for result in results:
            if result["success"]:
                instances.extend(result["instances"])
        return instances
```

**`aws_reporter/s3.py`**:
```python
"""S3 resource scanning."""

import boto3
from botocore.exceptions import ClientError
from typing import List, Dict, Optional

class S3Scanner:
    """Scan S3 buckets."""
    
    def __init__(self, profile: Optional[str] = None):
        self.session = boto3.Session(profile_name=profile)
        self.s3 = self.session.client("s3")
    
    def list_buckets(self) -> List[Dict]:
        """List all S3 buckets with details."""
        buckets = []
        
        try:
            response = self.s3.list_buckets()
        except ClientError as e:
            print(f"Error listing buckets: {e}")
            return []
        
        for bucket in response["Buckets"]:
            bucket_info = self._get_bucket_info(bucket["Name"], bucket["CreationDate"])
            buckets.append(bucket_info)
        
        return buckets
    
    def _get_bucket_info(self, bucket_name: str, created: str) -> Dict:
        """Get detailed info for a bucket."""
        info = {
            "bucket_name": bucket_name,
            "created": created,
            "region": self._get_bucket_region(bucket_name),
            "object_count": 0,
            "total_size_bytes": 0,
        }
        
        # Get object count and size
        try:
            paginator = self.s3.get_paginator("list_objects_v2")
            for page in paginator.paginate(Bucket=bucket_name):
                for obj in page.get("Contents", []):
                    info["object_count"] += 1
                    info["total_size_bytes"] += obj["Size"]
        except ClientError:
            pass
        
        info["total_size_gb"] = info["total_size_bytes"] / (1024 ** 3)
        
        return info
    
    def _get_bucket_region(self, bucket_name: str) -> str:
        """Get bucket region."""
        try:
            response = self.s3.get_bucket_location(Bucket=bucket_name)
            return response["LocationConstraint"] or "us-east-1"
        except ClientError:
            return "unknown"
```

**`aws_reporter/reports.py`**:
```python
"""Report generation."""

import json
import csv
from pathlib import Path
from datetime import datetime
from typing import List, Dict
import pandas as pd
from .utils import format_size, format_timestamp

class ReportGenerator:
    """Generate reports in various formats."""
    
    def __init__(self, output_dir: Path):
        self.output_dir = output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def generate_ec2_report(self, instances: List[Dict], format: str = "csv") -> Path:
        """Generate EC2 instance report."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"ec2_report_{timestamp}"
        
        df = pd.DataFrame(instances)
        
        if format == "csv":
            return self._to_csv(df, filename)
        elif format == "json":
            return self._to_json(instances, filename)
        elif format == "html":
            return self._to_html(df, filename, "EC2 Instance Report")
        else:
            raise ValueError(f"Unknown format: {format}")
    
    def generate_s3_report(self, buckets: List[Dict], format: str = "csv") -> Path:
        """Generate S3 bucket report."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"s3_report_{timestamp}"
        
        df = pd.DataFrame(buckets)
        
        if format == "csv":
            return self._to_csv(df, filename)
        elif format == "json":
            return self._to_json(buckets, filename)
        elif format == "html":
            return self._to_html(df, filename, "S3 Bucket Report")
        else:
            raise ValueError(f"Unknown format: {format}")
    
    def generate_summary(self, ec2_instances: List[Dict], s3_buckets: List[Dict]) -> Dict:
        """Generate summary statistics."""
        ec2_df = pd.DataFrame(ec2_instances) if ec2_instances else pd.DataFrame()
        s3_df = pd.DataFrame(s3_buckets) if s3_buckets else pd.DataFrame()
        
        summary = {
            "generated_at": datetime.now().isoformat(),
            "ec2": {},
            "s3": {}
        }
        
        if len(ec2_df) > 0:
            summary["ec2"] = {
                "total_instances": len(ec2_df),
                "by_state": ec2_df["state"].value_counts().to_dict(),
                "by_region": ec2_df["region"].value_counts().to_dict(),
                "by_type": ec2_df["type"].value_counts().to_dict(),
            }
        
        if len(s3_df) > 0:
            summary["s3"] = {
                "total_buckets": len(s3_df),
                "total_objects": int(s3_df["object_count"].sum()),
                "total_size_gb": round(s3_df["total_size_gb"].sum(), 2),
                "by_region": s3_df.groupby("region")["total_size_gb"].sum().to_dict(),
            }
        
        return summary
    
    def _to_csv(self, df: pd.DataFrame, filename: str) -> Path:
        """Export to CSV."""
        filepath = self.output_dir / f"{filename}.csv"
        df.to_csv(filepath, index=False)
        return filepath
    
    def _to_json(self, data: List[Dict], filename: str) -> Path:
        """Export to JSON."""
        filepath = self.output_dir / f"{filename}.json"
        with open(filepath, "w") as f:
            json.dump(data, f, indent=2, default=str)
        return filepath
    
    def _to_html(self, df: pd.DataFrame, filename: str, title: str) -> Path:
        """Export to HTML."""
        filepath = self.output_dir / f"{filename}.html"
        
        html = f"""<!DOCTYPE html>
<html>
<head>
    <title>{title}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        h1 {{ color: #232f3e; }}
        table {{ border-collapse: collapse; width: 100%; }}
        th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
        th {{ background-color: #232f3e; color: white; }}
        tr:nth-child(even) {{ background-color: #f2f2f2; }}
        .meta {{ color: #666; margin-bottom: 20px; }}
    </style>
</head>
<body>
    <h1>{title}</h1>
    <p class="meta">Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Rows: {len(df)}</p>
    {df.to_html(index=False)}
</body>
</html>"""
        
        filepath.write_text(html)
        return filepath
```

**`aws_reporter/cli.py`**:
```python
"""Command-line interface."""

import argparse
import sys
import json
from datetime import datetime
from .config import Config
from .ec2 import EC2Scanner
from .s3 import S3Scanner
from .reports import ReportGenerator
from .utils import format_size
from . import __version__

def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        prog="aws-reporter",
        description="AWS Resource Reporter - Scan and report on AWS resources"
    )
    parser.add_argument("--version", "-v", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--profile", "-p", help="AWS profile name")
    parser.add_argument("--regions", "-r", help="Comma-separated regions (default: us-east-1)")
    parser.add_argument("--output", "-o", default="reports", help="Output directory")
    parser.add_argument("--format", "-f", choices=["csv", "json", "html"], default="csv")
    
    subparsers = parser.add_subparsers(dest="command", help="Commands")
    
    # EC2 command
    ec2_parser = subparsers.add_parser("ec2", help="Scan EC2 instances")
    ec2_parser.add_argument("--all-regions", action="store_true", help="Scan all regions")
    
    # S3 command
    s3_parser = subparsers.add_parser("s3", help="Scan S3 buckets")
    
    # Full command
    full_parser = subparsers.add_parser("full", help="Full resource scan")
    full_parser.add_argument("--all-regions", action="store_true", help="Scan all regions")
    
    # Summary command
    summary_parser = subparsers.add_parser("summary", help="Quick summary")
    
    args = parser.parse_args()
    
    # Build config
    regions = args.regions.split(",") if args.regions else ["us-east-1"]
    config = Config(
        regions=regions,
        profile=args.profile,
        output_dir=args.output,
        output_format=args.format
    )
    
    # Get all regions if requested
    if hasattr(args, "all_regions") and args.all_regions:
        import boto3
        ec2 = boto3.client("ec2")
        response = ec2.describe_regions()
        config.regions = [r["RegionName"] for r in response["Regions"]]
    
    # Execute command
    if args.command == "ec2":
        run_ec2_scan(config)
    elif args.command == "s3":
        run_s3_scan(config)
    elif args.command == "full":
        run_full_scan(config)
    elif args.command == "summary":
        run_summary(config)
    else:
        parser.print_help()
        sys.exit(1)

def run_ec2_scan(config: Config):
    """Run EC2 scan."""
    print(f"Scanning EC2 instances in {len(config.regions)} region(s)...")
    
    scanner = EC2Scanner(profile=config.profile)
    instances = scanner.get_all_instances(config.regions)
    
    print(f"Found {len(instances)} instances")
    
    # Print summary
    print_ec2_summary(instances)
    
    # Generate report
    reporter = ReportGenerator(config.output_dir)
    filepath = reporter.generate_ec2_report(instances, config.output_format)
    print(f"\nReport saved to: {filepath}")

def run_s3_scan(config: Config):
    """Run S3 scan."""
    print("Scanning S3 buckets...")
    
    scanner = S3Scanner(profile=config.profile)
    buckets = scanner.list_buckets()
    
    print(f"Found {len(buckets)} buckets")
    
    # Print summary
    print_s3_summary(buckets)
    
    # Generate report
    reporter = ReportGenerator(config.output_dir)
    filepath = reporter.generate_s3_report(buckets, config.output_format)
    print(f"\nReport saved to: {filepath}")

def run_full_scan(config: Config):
    """Run full resource scan."""
    print("Running full AWS resource scan...")
    print(f"Regions: {', '.join(config.regions)}")
    print()
    
    # EC2
    print("Scanning EC2...")
    ec2_scanner = EC2Scanner(profile=config.profile)
    instances = ec2_scanner.get_all_instances(config.regions)
    print(f"  Found {len(instances)} instances")
    
    # S3
    print("Scanning S3...")
    s3_scanner = S3Scanner(profile=config.profile)
    buckets = s3_scanner.list_buckets()
    print(f"  Found {len(buckets)} buckets")
    
    # Generate reports
    reporter = ReportGenerator(config.output_dir)
    
    ec2_path = reporter.generate_ec2_report(instances, config.output_format)
    s3_path = reporter.generate_s3_report(buckets, config.output_format)
    
    # Generate summary
    summary = reporter.generate_summary(instances, buckets)
    summary_path = config.output_dir / "summary.json"
    with open(summary_path, "w") as f:
        json.dump(summary, f, indent=2)
    
    print(f"\nReports saved to: {config.output_dir}/")
    print(f"  - {ec2_path.name}")
    print(f"  - {s3_path.name}")
    print(f"  - summary.json")

def run_summary(config: Config):
    """Run quick summary."""
    print("AWS Resource Summary")
    print("=" * 50)
    
    # EC2
    ec2_scanner = EC2Scanner(profile=config.profile)
    instances = ec2_scanner.get_all_instances(config.regions)
    
    print(f"\nEC2 Instances: {len(instances)}")
    if instances:
        states = {}
        for i in instances:
            states[i["state"]] = states.get(i["state"], 0) + 1
        for state, count in sorted(states.items()):
            print(f"  {state}: {count}")
    
    # S3
    s3_scanner = S3Scanner(profile=config.profile)
    buckets = s3_scanner.list_buckets()
    
    total_size = sum(b["total_size_bytes"] for b in buckets)
    total_objects = sum(b["object_count"] for b in buckets)
    
    print(f"\nS3 Buckets: {len(buckets)}")
    print(f"  Total objects: {total_objects:,}")
    print(f"  Total size: {format_size(total_size)}")

def print_ec2_summary(instances):
    """Print EC2 summary to console."""
    if not instances:
        return
    
    print("\nBy State:")
    states = {}
    for i in instances:
        states[i["state"]] = states.get(i["state"], 0) + 1
    for state, count in sorted(states.items()):
        print(f"  {state}: {count}")
    
    print("\nBy Region:")
    regions = {}
    for i in instances:
        regions[i["region"]] = regions.get(i["region"], 0) + 1
    for region, count in sorted(regions.items()):
        print(f"  {region}: {count}")

def print_s3_summary(buckets):
    """Print S3 summary to console."""
    if not buckets:
        return
    
    total_size = sum(b["total_size_bytes"] for b in buckets)
    total_objects = sum(b["object_count"] for b in buckets)
    
    print(f"\nTotal objects: {total_objects:,}")
    print(f"Total size: {format_size(total_size)}")
    
    print("\nBy Region:")
    regions = {}
    for b in buckets:
        region = b["region"]
        if region not in regions:
            regions[region] = {"count": 0, "size": 0}
        regions[region]["count"] += 1
        regions[region]["size"] += b["total_size_bytes"]
    
    for region, data in sorted(regions.items()):
        print(f"  {region}: {data['count']} buckets, {format_size(data['size'])}")

if __name__ == "__main__":
    main()
```

---

## Exercise 3: Package Configuration

**`pyproject.toml`**:
```toml
[build-system]
requires = ["setuptools>=61.0"]
build-backend = "setuptools.build_meta"

[project]
name = "aws-reporter"
version = "1.0.0"
description = "AWS Resource Reporter - Scan and report on AWS resources"
readme = "README.md"
requires-python = ">=3.8"
dependencies = [
    "boto3>=1.26.0",
    "pandas>=1.5.0",
]

[project.scripts]
aws-reporter = "aws_reporter.cli:main"

[tool.setuptools.packages.find]
where = ["."]
```

**`requirements.txt`**:
```
boto3>=1.26.0
pandas>=1.5.0
openpyxl>=3.0.0
```

**`README.md`**:
```markdown
# AWS Resource Reporter

Scan and report on AWS resources (EC2, S3).

## Installation

```bash
pip install -e .
```

## Usage

```bash
# Quick summary
aws-reporter summary

# EC2 scan
aws-reporter ec2 --regions us-east-1,us-west-2

# S3 scan
aws-reporter s3

# Full scan with HTML output
aws-reporter full --all-regions --format html

# Use specific profile
aws-reporter ec2 --profile production
```

## Output

Reports are saved to `./reports/` by default.
```

---

## Running the Tool

```bash
# Install
cd week-4/project/aws_reporter
pip install -e .

# Run
aws-reporter summary
aws-reporter ec2 --regions us-east-1
aws-reporter s3 --format html
aws-reporter full --all-regions --format csv
```

---

## Key Takeaways

1. Structure code into focused modules (ec2.py, s3.py, reports.py)
2. Use dataclasses for configuration
3. Parallel region scanning speeds up multi-region queries
4. pandas simplifies data aggregation and export
5. CLI with subcommands provides flexible interface
6. Always handle boto3 ClientError exceptions

---

## Congratulations

You've completed the 4-week Python fast track. You now have:
- Core Python skills (variables, functions, classes, modules)
- File and JSON handling
- Error handling patterns
- Package creation and distribution
- AWS SDK (boto3) proficiency
- Data analysis with pandas

Keep building. The best way to learn is to solve real problems.

---

*Your next step: Apply these skills to automate something in your daily work.*
