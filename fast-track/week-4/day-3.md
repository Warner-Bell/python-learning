# Week 4, Day 3: S3 Operations - Managing Object Storage

**Goal**: List buckets, manage objects, and analyze S3 usage.

---

## The Concept (5 min)

S3 is AWS's object storage. Key concepts:
- **Bucket**: Container for objects (globally unique name)
- **Object**: File + metadata (identified by key)
- **Key**: Object's path within a bucket

```python
import boto3

s3 = boto3.client('s3')

# List buckets
response = s3.list_buckets()
for bucket in response['Buckets']:
    print(bucket['Name'])

# List objects in bucket
response = s3.list_objects_v2(Bucket='my-bucket')
for obj in response.get('Contents', []):
    print(obj['Key'], obj['Size'])
```

---

## Exercise 1: S3 Manager

Create `week-4/project/s3_manager.py`:

```python
"""
S3 Bucket and Object Manager
List, analyze, and manage S3 resources
"""
import boto3
from botocore.exceptions import ClientError
from datetime import datetime
from pathlib import Path

class S3Manager:
    """Manage S3 buckets and objects."""
    
    def __init__(self, region_name=None):
        """Initialize S3 manager."""
        self.s3_client = boto3.client('s3', region_name=region_name)
        self.s3_resource = boto3.resource('s3', region_name=region_name)
    
    def list_buckets(self):
        """
        List all S3 buckets.
        
        Returns:
            List of bucket dictionaries
        """
        response = self.s3_client.list_buckets()
        buckets = []
        
        for bucket in response['Buckets']:
            bucket_info = {
                'name': bucket['Name'],
                'created': bucket['CreationDate'],
                'region': self._get_bucket_region(bucket['Name'])
            }
            buckets.append(bucket_info)
        
        return buckets
    
    def _get_bucket_region(self, bucket_name):
        """Get the region of a bucket."""
        try:
            response = self.s3_client.get_bucket_location(Bucket=bucket_name)
            # None means us-east-1
            return response['LocationConstraint'] or 'us-east-1'
        except ClientError:
            return 'unknown'
    
    def list_objects(self, bucket_name, prefix='', max_keys=1000):
        """
        List objects in a bucket.
        
        Args:
            bucket_name: Bucket name
            prefix: Filter by prefix (folder path)
            max_keys: Maximum objects to return
            
        Returns:
            List of object dictionaries
        """
        objects = []
        paginator = self.s3_client.get_paginator('list_objects_v2')
        
        page_iterator = paginator.paginate(
            Bucket=bucket_name,
            Prefix=prefix,
            PaginationConfig={'MaxItems': max_keys}
        )
        
        for page in page_iterator:
            for obj in page.get('Contents', []):
                objects.append({
                    'key': obj['Key'],
                    'size': obj['Size'],
                    'last_modified': obj['LastModified'],
                    'storage_class': obj.get('StorageClass', 'STANDARD'),
                    'etag': obj['ETag'].strip('"')
                })
        
        return objects
    
    def get_bucket_size(self, bucket_name, prefix=''):
        """
        Calculate total size of objects in a bucket.
        
        Args:
            bucket_name: Bucket name
            prefix: Optional prefix to filter
            
        Returns:
            Dict with count and size
        """
        total_size = 0
        total_count = 0
        
        paginator = self.s3_client.get_paginator('list_objects_v2')
        
        for page in paginator.paginate(Bucket=bucket_name, Prefix=prefix):
            for obj in page.get('Contents', []):
                total_size += obj['Size']
                total_count += 1
        
        return {
            'bucket': bucket_name,
            'prefix': prefix,
            'object_count': total_count,
            'total_bytes': total_size,
            'total_gb': total_size / (1024 ** 3)
        }
    
    def get_object(self, bucket_name, key):
        """
        Get object metadata.
        
        Args:
            bucket_name: Bucket name
            key: Object key
            
        Returns:
            Object metadata dict or None
        """
        try:
            response = self.s3_client.head_object(Bucket=bucket_name, Key=key)
            return {
                'key': key,
                'size': response['ContentLength'],
                'content_type': response.get('ContentType', ''),
                'last_modified': response['LastModified'],
                'etag': response['ETag'].strip('"'),
                'metadata': response.get('Metadata', {})
            }
        except ClientError as e:
            if e.response['Error']['Code'] == '404':
                return None
            raise
    
    def download_object(self, bucket_name, key, local_path):
        """
        Download an object to local file.
        
        Args:
            bucket_name: Bucket name
            key: Object key
            local_path: Local file path
        """
        local_path = Path(local_path)
        local_path.parent.mkdir(parents=True, exist_ok=True)
        
        self.s3_client.download_file(bucket_name, key, str(local_path))
        return local_path
    
    def upload_object(self, local_path, bucket_name, key=None, metadata=None):
        """
        Upload a local file to S3.
        
        Args:
            local_path: Local file path
            bucket_name: Bucket name
            key: Object key (default: filename)
            metadata: Optional metadata dict
        """
        local_path = Path(local_path)
        key = key or local_path.name
        
        extra_args = {}
        if metadata:
            extra_args['Metadata'] = metadata
        
        self.s3_client.upload_file(
            str(local_path),
            bucket_name,
            key,
            ExtraArgs=extra_args if extra_args else None
        )
        
        return f"s3://{bucket_name}/{key}"
    
    def delete_object(self, bucket_name, key):
        """Delete an object."""
        self.s3_client.delete_object(Bucket=bucket_name, Key=key)
    
    def generate_presigned_url(self, bucket_name, key, expiration=3600):
        """
        Generate a presigned URL for temporary access.
        
        Args:
            bucket_name: Bucket name
            key: Object key
            expiration: URL expiration in seconds
            
        Returns:
            Presigned URL string
        """
        return self.s3_client.generate_presigned_url(
            'get_object',
            Params={'Bucket': bucket_name, 'Key': key},
            ExpiresIn=expiration
        )


def format_size(bytes):
    """Format bytes as human-readable."""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if bytes < 1024:
            return f"{bytes:.2f} {unit}"
        bytes /= 1024
    return f"{bytes:.2f} PB"


# Test the S3 manager
if __name__ == "__main__":
    print("=== S3 Manager Test ===\n")
    
    manager = S3Manager()
    
    # List buckets
    print("S3 Buckets:")
    print(f"{'Name':<40} {'Region':<15} {'Created'}")
    print("-" * 75)
    
    buckets = manager.list_buckets()
    for bucket in buckets:
        created = bucket['created'].strftime('%Y-%m-%d')
        print(f"{bucket['name']:<40} {bucket['region']:<15} {created}")
    
    print(f"\nTotal buckets: {len(buckets)}")
    
    # If buckets exist, show details for first one
    if buckets:
        bucket_name = buckets[0]['name']
        print(f"\n--- Details for '{bucket_name}' ---")
        
        size_info = manager.get_bucket_size(bucket_name)
        print(f"Objects: {size_info['object_count']}")
        print(f"Total size: {format_size(size_info['total_bytes'])}")
        
        # List first 10 objects
        objects = manager.list_objects(bucket_name, max_keys=10)
        if objects:
            print(f"\nFirst {len(objects)} objects:")
            for obj in objects:
                print(f"  {obj['key'][:50]:<50} {format_size(obj['size'])}")
```

---

## Exercise 2: S3 Inventory Report

Create `week-4/project/s3_report.py`:

```python
"""
S3 Inventory Report
Comprehensive S3 usage analysis
"""
import boto3
from datetime import datetime
from collections import defaultdict
from s3_manager import S3Manager, format_size

def generate_s3_inventory():
    """Generate comprehensive S3 inventory report."""
    manager = S3Manager()
    buckets = manager.list_buckets()
    
    report = {
        'generated_at': datetime.now().isoformat(),
        'total_buckets': len(buckets),
        'total_objects': 0,
        'total_size_bytes': 0,
        'by_region': defaultdict(lambda: {'buckets': 0, 'objects': 0, 'size': 0}),
        'by_storage_class': defaultdict(lambda: {'objects': 0, 'size': 0}),
        'buckets': []
    }
    
    for bucket in buckets:
        bucket_name = bucket['name']
        region = bucket['region']
        
        print(f"Analyzing {bucket_name}...", end=" ", flush=True)
        
        try:
            # Get bucket size
            size_info = manager.get_bucket_size(bucket_name)
            
            # Get storage class breakdown
            storage_breakdown = analyze_storage_classes(manager, bucket_name)
            
            bucket_data = {
                'name': bucket_name,
                'region': region,
                'created': bucket['created'].isoformat(),
                'object_count': size_info['object_count'],
                'total_bytes': size_info['total_bytes'],
                'storage_classes': storage_breakdown
            }
            
            report['buckets'].append(bucket_data)
            report['total_objects'] += size_info['object_count']
            report['total_size_bytes'] += size_info['total_bytes']
            report['by_region'][region]['buckets'] += 1
            report['by_region'][region]['objects'] += size_info['object_count']
            report['by_region'][region]['size'] += size_info['total_bytes']
            
            for sc, data in storage_breakdown.items():
                report['by_storage_class'][sc]['objects'] += data['count']
                report['by_storage_class'][sc]['size'] += data['size']
            
            print(f"{size_info['object_count']} objects, {format_size(size_info['total_bytes'])}")
            
        except Exception as e:
            print(f"Error: {e}")
            report['buckets'].append({
                'name': bucket_name,
                'region': region,
                'error': str(e)
            })
    
    return report

def analyze_storage_classes(manager, bucket_name):
    """Analyze storage class distribution in a bucket."""
    breakdown = defaultdict(lambda: {'count': 0, 'size': 0})
    
    paginator = manager.s3_client.get_paginator('list_objects_v2')
    
    for page in paginator.paginate(Bucket=bucket_name):
        for obj in page.get('Contents', []):
            sc = obj.get('StorageClass', 'STANDARD')
            breakdown[sc]['count'] += 1
            breakdown[sc]['size'] += obj['Size']
    
    return dict(breakdown)

def print_inventory_report(report):
    """Print formatted inventory report."""
    print("\n" + "=" * 70)
    print("S3 INVENTORY REPORT")
    print(f"Generated: {report['generated_at']}")
    print("=" * 70)
    
    # Summary
    print(f"\nSUMMARY")
    print(f"  Total buckets: {report['total_buckets']}")
    print(f"  Total objects: {report['total_objects']:,}")
    print(f"  Total size: {format_size(report['total_size_bytes'])}")
    
    # By region
    print(f"\nBY REGION")
    print(f"{'Region':<20} {'Buckets':<10} {'Objects':<15} {'Size':<15}")
    print("-" * 60)
    for region, data in sorted(report['by_region'].items()):
        print(
            f"{region:<20} "
            f"{data['buckets']:<10} "
            f"{data['objects']:<15,} "
            f"{format_size(data['size']):<15}"
        )
    
    # By storage class
    print(f"\nBY STORAGE CLASS")
    print(f"{'Storage Class':<20} {'Objects':<15} {'Size':<15}")
    print("-" * 50)
    for sc, data in sorted(report['by_storage_class'].items()):
        print(
            f"{sc:<20} "
            f"{data['objects']:<15,} "
            f"{format_size(data['size']):<15}"
        )
    
    # Top buckets by size
    print(f"\nTOP 10 BUCKETS BY SIZE")
    print(f"{'Bucket':<40} {'Objects':<12} {'Size':<15}")
    print("-" * 70)
    
    sorted_buckets = sorted(
        [b for b in report['buckets'] if 'error' not in b],
        key=lambda x: x['total_bytes'],
        reverse=True
    )[:10]
    
    for bucket in sorted_buckets:
        print(
            f"{bucket['name'][:39]:<40} "
            f"{bucket['object_count']:<12,} "
            f"{format_size(bucket['total_bytes']):<15}"
        )

def export_report_json(report, filepath):
    """Export report to JSON."""
    import json
    
    # Convert defaultdicts to regular dicts
    report_copy = dict(report)
    report_copy['by_region'] = dict(report['by_region'])
    report_copy['by_storage_class'] = dict(report['by_storage_class'])
    
    with open(filepath, 'w') as f:
        json.dump(report_copy, f, indent=2, default=str)
    
    print(f"\nReport exported to {filepath}")


# Run the report
if __name__ == "__main__":
    print("Generating S3 inventory report...\n")
    
    report = generate_s3_inventory()
    print_inventory_report(report)
    
    # Export to JSON
    # export_report_json(report, 's3_inventory.json')
```

---

## Exercise 3: S3 Cleanup Tool

Create `week-4/project/s3_cleanup.py`:

```python
"""
S3 Cleanup Tool
Find and optionally delete old/large objects
"""
from datetime import datetime, timedelta, timezone
from s3_manager import S3Manager, format_size

def find_old_objects(manager, bucket_name, days_old=90, prefix=''):
    """
    Find objects older than specified days.
    
    Args:
        manager: S3Manager instance
        bucket_name: Bucket name
        days_old: Age threshold in days
        prefix: Optional prefix filter
        
    Returns:
        List of old objects
    """
    cutoff = datetime.now(timezone.utc) - timedelta(days=days_old)
    old_objects = []
    
    paginator = manager.s3_client.get_paginator('list_objects_v2')
    
    for page in paginator.paginate(Bucket=bucket_name, Prefix=prefix):
        for obj in page.get('Contents', []):
            if obj['LastModified'] < cutoff:
                old_objects.append({
                    'key': obj['Key'],
                    'size': obj['Size'],
                    'last_modified': obj['LastModified'],
                    'age_days': (datetime.now(timezone.utc) - obj['LastModified']).days
                })
    
    return old_objects

def find_large_objects(manager, bucket_name, min_size_mb=100, prefix=''):
    """
    Find objects larger than specified size.
    
    Args:
        manager: S3Manager instance
        bucket_name: Bucket name
        min_size_mb: Minimum size in MB
        prefix: Optional prefix filter
        
    Returns:
        List of large objects
    """
    min_size_bytes = min_size_mb * 1024 * 1024
    large_objects = []
    
    paginator = manager.s3_client.get_paginator('list_objects_v2')
    
    for page in paginator.paginate(Bucket=bucket_name, Prefix=prefix):
        for obj in page.get('Contents', []):
            if obj['Size'] >= min_size_bytes:
                large_objects.append({
                    'key': obj['Key'],
                    'size': obj['Size'],
                    'last_modified': obj['LastModified']
                })
    
    return sorted(large_objects, key=lambda x: x['size'], reverse=True)

def find_incomplete_uploads(manager, bucket_name):
    """Find incomplete multipart uploads."""
    incomplete = []
    
    paginator = manager.s3_client.get_paginator('list_multipart_uploads')
    
    try:
        for page in paginator.paginate(Bucket=bucket_name):
            for upload in page.get('Uploads', []):
                incomplete.append({
                    'key': upload['Key'],
                    'upload_id': upload['UploadId'],
                    'initiated': upload['Initiated']
                })
    except Exception:
        pass  # Bucket might not have any multipart uploads
    
    return incomplete

def analyze_bucket_cleanup(bucket_name, days_old=90, min_size_mb=100):
    """
    Analyze a bucket for cleanup opportunities.
    
    Args:
        bucket_name: Bucket name
        days_old: Age threshold for old objects
        min_size_mb: Size threshold for large objects
        
    Returns:
        Cleanup analysis dict
    """
    manager = S3Manager()
    
    print(f"Analyzing {bucket_name}...")
    
    # Find old objects
    print("  Finding old objects...", end=" ", flush=True)
    old_objects = find_old_objects(manager, bucket_name, days_old)
    old_size = sum(o['size'] for o in old_objects)
    print(f"{len(old_objects)} found")
    
    # Find large objects
    print("  Finding large objects...", end=" ", flush=True)
    large_objects = find_large_objects(manager, bucket_name, min_size_mb)
    large_size = sum(o['size'] for o in large_objects)
    print(f"{len(large_objects)} found")
    
    # Find incomplete uploads
    print("  Finding incomplete uploads...", end=" ", flush=True)
    incomplete = find_incomplete_uploads(manager, bucket_name)
    print(f"{len(incomplete)} found")
    
    return {
        'bucket': bucket_name,
        'old_objects': {
            'threshold_days': days_old,
            'count': len(old_objects),
            'total_size': old_size,
            'objects': old_objects[:20]  # Top 20
        },
        'large_objects': {
            'threshold_mb': min_size_mb,
            'count': len(large_objects),
            'total_size': large_size,
            'objects': large_objects[:20]  # Top 20
        },
        'incomplete_uploads': {
            'count': len(incomplete),
            'uploads': incomplete
        },
        'potential_savings': old_size + large_size
    }

def print_cleanup_report(analysis):
    """Print cleanup analysis report."""
    print("\n" + "=" * 60)
    print(f"CLEANUP ANALYSIS: {analysis['bucket']}")
    print("=" * 60)
    
    # Old objects
    old = analysis['old_objects']
    print(f"\nOLD OBJECTS (>{old['threshold_days']} days)")
    print(f"  Count: {old['count']:,}")
    print(f"  Total size: {format_size(old['total_size'])}")
    if old['objects']:
        print(f"  Examples:")
        for obj in old['objects'][:5]:
            print(f"    {obj['key'][:50]} ({obj['age_days']} days old)")
    
    # Large objects
    large = analysis['large_objects']
    print(f"\nLARGE OBJECTS (>{large['threshold_mb']} MB)")
    print(f"  Count: {large['count']:,}")
    print(f"  Total size: {format_size(large['total_size'])}")
    if large['objects']:
        print(f"  Largest:")
        for obj in large['objects'][:5]:
            print(f"    {obj['key'][:50]} ({format_size(obj['size'])})")
    
    # Incomplete uploads
    incomplete = analysis['incomplete_uploads']
    print(f"\nINCOMPLETE MULTIPART UPLOADS")
    print(f"  Count: {incomplete['count']}")
    
    # Summary
    print(f"\nPOTENTIAL SAVINGS")
    print(f"  {format_size(analysis['potential_savings'])}")


# Run cleanup analysis
if __name__ == "__main__":
    print("=== S3 Cleanup Analysis ===\n")
    
    manager = S3Manager()
    buckets = manager.list_buckets()
    
    if not buckets:
        print("No buckets found")
    else:
        # Analyze first bucket as example
        bucket_name = buckets[0]['name']
        analysis = analyze_bucket_cleanup(bucket_name)
        print_cleanup_report(analysis)
```

---

## Key Takeaways

1. Use `list_objects_v2` (not `list_objects`) with pagination
2. Bucket location `None` means `us-east-1`
3. Storage class affects cost; analyze distribution
4. Presigned URLs provide temporary access without credentials
5. Always paginate when listing objects (buckets can have millions)
6. Incomplete multipart uploads consume storage silently

---

## Tomorrow's Preview

Day 4: pandas for data analysis. We'll structure our AWS data for reporting.

---

*Run the S3 inventory against your account. Find your largest buckets.*
