# Week 4, Day 4: pandas Intro - Data Analysis for AWS

**Goal**: Use pandas to analyze and report on AWS resource data.

---

## The Concept (5 min)

pandas is Python's data analysis library. It excels at:
- Tabular data manipulation
- Aggregation and grouping
- Data transformation
- Export to various formats

```bash
pip install pandas
```

```python
import pandas as pd

# Create DataFrame from list of dicts
data = [
    {'name': 'Alice', 'age': 30},
    {'name': 'Bob', 'age': 25}
]
df = pd.DataFrame(data)

# Basic operations
df.head()           # First 5 rows
df.info()           # Column types and counts
df.describe()       # Statistics for numeric columns
df['age'].mean()    # Column average
```

---

## Exercise 1: pandas Basics with AWS Data

Create `week-4/project/pandas_basics.py`:

```python
"""
pandas Basics with AWS-like Data
"""
import pandas as pd
from datetime import datetime, timedelta
import random

# Generate sample EC2 data
def generate_sample_ec2_data(n=50):
    """Generate sample EC2 instance data."""
    instance_types = ['t2.micro', 't2.small', 't3.medium', 'm5.large', 'c5.xlarge']
    states = ['running', 'stopped', 'running', 'running', 'stopped']  # Weighted
    regions = ['us-east-1', 'us-west-2', 'eu-west-1', 'ap-southeast-1']
    environments = ['production', 'staging', 'development', 'testing']
    
    data = []
    for i in range(n):
        launch_date = datetime.now() - timedelta(days=random.randint(1, 365))
        data.append({
            'instance_id': f'i-{random.randint(10000000, 99999999):08x}',
            'name': f'server-{i+1:03d}',
            'type': random.choice(instance_types),
            'state': random.choice(states),
            'region': random.choice(regions),
            'environment': random.choice(environments),
            'launch_time': launch_date,
            'monthly_cost': random.uniform(10, 500)
        })
    return data

# Create DataFrame
print("=== pandas Basics ===\n")

data = generate_sample_ec2_data(50)
df = pd.DataFrame(data)

# Basic info
print("DataFrame Info:")
print(f"Shape: {df.shape} (rows, columns)")
print(f"Columns: {list(df.columns)}")
print()

# First few rows
print("First 5 rows:")
print(df.head())
print()

# Data types
print("Data types:")
print(df.dtypes)
print()

# Basic statistics
print("Cost statistics:")
print(df['monthly_cost'].describe())
print()

# Filtering
print("Running instances:")
running = df[df['state'] == 'running']
print(f"Count: {len(running)}")
print()

# Multiple conditions
print("Running production instances:")
prod_running = df[(df['state'] == 'running') & (df['environment'] == 'production')]
print(f"Count: {len(prod_running)}")
print()

# Grouping
print("Instances by region:")
by_region = df.groupby('region').size()
print(by_region)
print()

print("Instances by state and region:")
by_state_region = df.groupby(['state', 'region']).size().unstack(fill_value=0)
print(by_state_region)
print()

# Aggregation
print("Cost by environment:")
cost_by_env = df.groupby('environment')['monthly_cost'].agg(['sum', 'mean', 'count'])
print(cost_by_env.round(2))
print()

# Sorting
print("Top 5 most expensive instances:")
top_cost = df.nlargest(5, 'monthly_cost')[['name', 'type', 'environment', 'monthly_cost']]
print(top_cost)
```

---

## Exercise 2: AWS Resource Analyzer

Create `week-4/project/aws_analyzer.py`:

```python
"""
AWS Resource Analyzer using pandas
Analyze EC2 and S3 data with pandas
"""
import pandas as pd
from datetime import datetime
import boto3
from botocore.exceptions import ClientError

class AWSAnalyzer:
    """Analyze AWS resources using pandas."""
    
    def __init__(self):
        self.ec2_client = boto3.client('ec2')
        self.s3_client = boto3.client('s3')
    
    def get_ec2_dataframe(self, regions=None):
        """
        Get EC2 instances as pandas DataFrame.
        
        Args:
            regions: List of regions (default: current region only)
            
        Returns:
            pandas DataFrame
        """
        if regions is None:
            regions = [boto3.session.Session().region_name or 'us-east-1']
        
        all_instances = []
        
        for region in regions:
            ec2 = boto3.client('ec2', region_name=region)
            paginator = ec2.get_paginator('describe_instances')
            
            for page in paginator.paginate():
                for reservation in page['Reservations']:
                    for instance in reservation['Instances']:
                        # Extract tags
                        tags = {t['Key']: t['Value'] for t in instance.get('Tags', [])}
                        
                        all_instances.append({
                            'instance_id': instance['InstanceId'],
                            'name': tags.get('Name', ''),
                            'type': instance['InstanceType'],
                            'state': instance['State']['Name'],
                            'region': region,
                            'az': instance['Placement']['AvailabilityZone'],
                            'private_ip': instance.get('PrivateIpAddress', ''),
                            'public_ip': instance.get('PublicIpAddress', ''),
                            'launch_time': instance['LaunchTime'],
                            'environment': tags.get('Environment', tags.get('Env', '')),
                            'owner': tags.get('Owner', ''),
                            'vpc_id': instance.get('VpcId', ''),
                        })
        
        return pd.DataFrame(all_instances)
    
    def get_s3_dataframe(self):
        """
        Get S3 buckets as pandas DataFrame.
        
        Returns:
            pandas DataFrame
        """
        buckets = []
        response = self.s3_client.list_buckets()
        
        for bucket in response['Buckets']:
            bucket_name = bucket['Name']
            
            # Get region
            try:
                location = self.s3_client.get_bucket_location(Bucket=bucket_name)
                region = location['LocationConstraint'] or 'us-east-1'
            except ClientError:
                region = 'unknown'
            
            # Get object count and size (can be slow for large buckets)
            try:
                total_size = 0
                total_count = 0
                paginator = self.s3_client.get_paginator('list_objects_v2')
                for page in paginator.paginate(Bucket=bucket_name):
                    for obj in page.get('Contents', []):
                        total_size += obj['Size']
                        total_count += 1
            except ClientError:
                total_size = 0
                total_count = 0
            
            buckets.append({
                'bucket_name': bucket_name,
                'region': region,
                'created': bucket['CreationDate'],
                'object_count': total_count,
                'total_size_bytes': total_size,
                'total_size_gb': total_size / (1024**3)
            })
        
        return pd.DataFrame(buckets)
    
    def analyze_ec2(self, df):
        """Generate EC2 analysis report."""
        report = {
            'total_instances': len(df),
            'by_state': df['state'].value_counts().to_dict(),
            'by_type': df['type'].value_counts().to_dict(),
            'by_region': df['region'].value_counts().to_dict(),
        }
        
        # Running instances breakdown
        running = df[df['state'] == 'running']
        report['running_count'] = len(running)
        report['running_by_type'] = running['type'].value_counts().to_dict()
        
        return report
    
    def analyze_s3(self, df):
        """Generate S3 analysis report."""
        return {
            'total_buckets': len(df),
            'total_objects': df['object_count'].sum(),
            'total_size_gb': df['total_size_gb'].sum(),
            'by_region': df.groupby('region')['total_size_gb'].sum().to_dict(),
            'largest_buckets': df.nlargest(5, 'total_size_bytes')[
                ['bucket_name', 'total_size_gb', 'object_count']
            ].to_dict('records')
        }


def print_ec2_analysis(df):
    """Print EC2 analysis."""
    print("=" * 60)
    print("EC2 INSTANCE ANALYSIS")
    print("=" * 60)
    
    print(f"\nTotal instances: {len(df)}")
    
    print("\nBy State:")
    print(df['state'].value_counts().to_string())
    
    print("\nBy Instance Type:")
    print(df['type'].value_counts().head(10).to_string())
    
    print("\nBy Region:")
    print(df['region'].value_counts().to_string())
    
    # Running instances by type
    running = df[df['state'] == 'running']
    if len(running) > 0:
        print(f"\nRunning Instances by Type:")
        print(running['type'].value_counts().to_string())
    
    # Age analysis
    if 'launch_time' in df.columns:
        df['age_days'] = (datetime.now(df['launch_time'].iloc[0].tzinfo) - df['launch_time']).dt.days
        print(f"\nInstance Age Statistics:")
        print(df['age_days'].describe().to_string())

def print_s3_analysis(df):
    """Print S3 analysis."""
    print("=" * 60)
    print("S3 BUCKET ANALYSIS")
    print("=" * 60)
    
    print(f"\nTotal buckets: {len(df)}")
    print(f"Total objects: {df['object_count'].sum():,}")
    print(f"Total size: {df['total_size_gb'].sum():.2f} GB")
    
    print("\nBy Region:")
    by_region = df.groupby('region').agg({
        'bucket_name': 'count',
        'total_size_gb': 'sum'
    }).rename(columns={'bucket_name': 'buckets'})
    print(by_region.to_string())
    
    print("\nLargest Buckets:")
    largest = df.nlargest(5, 'total_size_bytes')[['bucket_name', 'total_size_gb', 'object_count']]
    print(largest.to_string(index=False))


# Test with real or sample data
if __name__ == "__main__":
    print("=== AWS Resource Analyzer ===\n")
    
    analyzer = AWSAnalyzer()
    
    # Try to get real data, fall back to sample
    try:
        print("Fetching EC2 data...")
        ec2_df = analyzer.get_ec2_dataframe()
        if len(ec2_df) > 0:
            print_ec2_analysis(ec2_df)
        else:
            print("No EC2 instances found")
    except Exception as e:
        print(f"Could not fetch EC2 data: {e}")
        print("Using sample data instead...")
        
        # Use sample data from pandas_basics
        from pandas_basics import generate_sample_ec2_data
        ec2_df = pd.DataFrame(generate_sample_ec2_data(50))
        print_ec2_analysis(ec2_df)
```

---

## Exercise 3: Export and Reporting

Create `week-4/project/aws_reports.py`:

```python
"""
AWS Report Generator
Export AWS data to various formats
"""
import pandas as pd
from datetime import datetime
from pathlib import Path

class AWSReportGenerator:
    """Generate reports from AWS data."""
    
    def __init__(self, output_dir='reports'):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
    
    def export_csv(self, df, filename):
        """Export DataFrame to CSV."""
        filepath = self.output_dir / f"{filename}.csv"
        df.to_csv(filepath, index=False)
        print(f"Exported to {filepath}")
        return filepath
    
    def export_excel(self, dataframes, filename):
        """
        Export multiple DataFrames to Excel workbook.
        
        Args:
            dataframes: Dict of sheet_name -> DataFrame
            filename: Output filename (without extension)
        """
        filepath = self.output_dir / f"{filename}.xlsx"
        
        with pd.ExcelWriter(filepath, engine='openpyxl') as writer:
            for sheet_name, df in dataframes.items():
                df.to_excel(writer, sheet_name=sheet_name, index=False)
        
        print(f"Exported to {filepath}")
        return filepath
    
    def export_html(self, df, filename, title="AWS Report"):
        """Export DataFrame to HTML."""
        filepath = self.output_dir / f"{filename}.html"
        
        html = f"""
        <!DOCTYPE html>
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
                tr:hover {{ background-color: #ddd; }}
                .summary {{ background-color: #f9f9f9; padding: 15px; margin-bottom: 20px; }}
            </style>
        </head>
        <body>
            <h1>{title}</h1>
            <div class="summary">
                <p>Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                <p>Total rows: {len(df)}</p>
            </div>
            {df.to_html(index=False, classes='data-table')}
        </body>
        </html>
        """
        
        filepath.write_text(html)
        print(f"Exported to {filepath}")
        return filepath
    
    def generate_summary_report(self, ec2_df=None, s3_df=None):
        """Generate a summary report combining EC2 and S3 data."""
        report_data = {
            'generated_at': datetime.now().isoformat(),
            'sections': []
        }
        
        if ec2_df is not None and len(ec2_df) > 0:
            ec2_summary = {
                'name': 'EC2 Instances',
                'total': len(ec2_df),
                'by_state': ec2_df['state'].value_counts().to_dict(),
                'by_region': ec2_df['region'].value_counts().to_dict(),
            }
            report_data['sections'].append(ec2_summary)
        
        if s3_df is not None and len(s3_df) > 0:
            s3_summary = {
                'name': 'S3 Buckets',
                'total': len(s3_df),
                'total_size_gb': s3_df['total_size_gb'].sum(),
                'by_region': s3_df.groupby('region')['total_size_gb'].sum().to_dict(),
            }
            report_data['sections'].append(s3_summary)
        
        return report_data
    
    def create_pivot_report(self, df, index, columns, values, aggfunc='count'):
        """
        Create a pivot table report.
        
        Args:
            df: Source DataFrame
            index: Row grouping column
            columns: Column grouping column
            values: Values to aggregate
            aggfunc: Aggregation function
            
        Returns:
            Pivot table DataFrame
        """
        return pd.pivot_table(
            df,
            index=index,
            columns=columns,
            values=values,
            aggfunc=aggfunc,
            fill_value=0
        )


# Test report generation
if __name__ == "__main__":
    print("=== AWS Report Generator ===\n")
    
    # Generate sample data
    from pandas_basics import generate_sample_ec2_data
    ec2_df = pd.DataFrame(generate_sample_ec2_data(100))
    
    # Create report generator
    reporter = AWSReportGenerator(output_dir='week-4/project/reports')
    
    # Export to CSV
    reporter.export_csv(ec2_df, 'ec2_instances')
    
    # Export to HTML
    reporter.export_html(ec2_df, 'ec2_report', title='EC2 Instance Report')
    
    # Create pivot table
    pivot = reporter.create_pivot_report(
        ec2_df,
        index='region',
        columns='state',
        values='instance_id',
        aggfunc='count'
    )
    print("\nInstances by Region and State:")
    print(pivot)
    
    # Export pivot to CSV
    reporter.export_csv(pivot.reset_index(), 'ec2_pivot')
    
    # Cost analysis
    cost_by_env = ec2_df.groupby('environment').agg({
        'monthly_cost': ['sum', 'mean', 'count']
    }).round(2)
    cost_by_env.columns = ['total_cost', 'avg_cost', 'instance_count']
    print("\nCost by Environment:")
    print(cost_by_env)
    
    reporter.export_csv(cost_by_env.reset_index(), 'cost_by_environment')
    
    print("\nReports generated in week-4/project/reports/")
```

---

## pandas Cheat Sheet

```python
import pandas as pd

# Create DataFrame
df = pd.DataFrame(data)           # From list of dicts
df = pd.read_csv('file.csv')      # From CSV
df = pd.read_json('file.json')    # From JSON

# Inspect
df.head(10)                       # First 10 rows
df.tail(5)                        # Last 5 rows
df.shape                          # (rows, columns)
df.columns                        # Column names
df.dtypes                         # Column types
df.info()                         # Summary
df.describe()                     # Statistics

# Select
df['column']                      # Single column (Series)
df[['col1', 'col2']]              # Multiple columns
df.loc[0]                         # Row by label
df.iloc[0]                        # Row by position
df.loc[0:5, 'column']             # Slice

# Filter
df[df['col'] > 10]                # Condition
df[df['col'].isin(['a', 'b'])]    # In list
df[(df['a'] > 1) & (df['b'] < 5)] # Multiple conditions
df.query('col > 10')              # Query string

# Group and aggregate
df.groupby('col').size()          # Count per group
df.groupby('col')['val'].sum()    # Sum per group
df.groupby('col').agg({           # Multiple aggregations
    'val1': 'sum',
    'val2': 'mean'
})

# Sort
df.sort_values('col')             # Ascending
df.sort_values('col', ascending=False)
df.nlargest(5, 'col')             # Top 5
df.nsmallest(5, 'col')            # Bottom 5

# Transform
df['new'] = df['col'] * 2         # New column
df['col'] = df['col'].apply(func) # Apply function
df.rename(columns={'old': 'new'}) # Rename columns
df.drop(columns=['col'])          # Drop columns

# Export
df.to_csv('file.csv', index=False)
df.to_json('file.json')
df.to_excel('file.xlsx')
df.to_html('file.html')
```

---

## Key Takeaways

1. pandas DataFrames are perfect for AWS resource data
2. `groupby()` + `agg()` for summarization
3. Filter with boolean indexing: `df[df['col'] > value]`
4. Export to CSV, Excel, HTML, JSON easily
5. Pivot tables for cross-tabulation
6. Use `value_counts()` for quick frequency analysis

---

## Tomorrow's Preview

Day 5: Complete AWS resource reporter. We'll combine everything into a production tool.

---

*Analyze your real AWS data with pandas. Find patterns in your resource usage.*
