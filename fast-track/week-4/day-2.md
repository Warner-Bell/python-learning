# Week 4, Day 2: EC2 Operations - Managing Instances

**Goal**: List, filter, and manage EC2 instances programmatically.

---

## The Concept (5 min)

EC2 is AWS's compute service. With boto3, you can:
- List and filter instances
- Start, stop, terminate instances
- Get instance details and metrics
- Manage tags

---

## Exercise 1: EC2 Instance Lister

Create `week-4/project/ec2_manager.py`:

```python
"""
EC2 Instance Manager
List, filter, and manage EC2 instances
"""
import boto3
from botocore.exceptions import ClientError
from datetime import datetime

class EC2Manager:
    """Manage EC2 instances."""
    
    def __init__(self, region_name='us-east-1'):
        """Initialize EC2 manager."""
        self.region = region_name
        self.ec2_client = boto3.client('ec2', region_name=region_name)
        self.ec2_resource = boto3.resource('ec2', region_name=region_name)
    
    def list_instances(self, filters=None, include_terminated=False):
        """
        List EC2 instances with optional filters.
        
        Args:
            filters: List of filter dicts [{'Name': 'tag:Env', 'Values': ['prod']}]
            include_terminated: Include terminated instances
            
        Returns:
            List of instance dictionaries
        """
        filters = filters or []
        
        if not include_terminated:
            filters.append({
                'Name': 'instance-state-name',
                'Values': ['pending', 'running', 'stopping', 'stopped']
            })
        
        instances = []
        paginator = self.ec2_client.get_paginator('describe_instances')
        
        for page in paginator.paginate(Filters=filters):
            for reservation in page['Reservations']:
                for instance in reservation['Instances']:
                    instances.append(self._parse_instance(instance))
        
        return instances
    
    def _parse_instance(self, instance):
        """Parse instance data into clean dictionary."""
        # Get name from tags
        name = ''
        tags = {}
        for tag in instance.get('Tags', []):
            tags[tag['Key']] = tag['Value']
            if tag['Key'] == 'Name':
                name = tag['Value']
        
        return {
            'id': instance['InstanceId'],
            'name': name,
            'type': instance['InstanceType'],
            'state': instance['State']['Name'],
            'az': instance['Placement']['AvailabilityZone'],
            'private_ip': instance.get('PrivateIpAddress', ''),
            'public_ip': instance.get('PublicIpAddress', ''),
            'launch_time': instance['LaunchTime'],
            'tags': tags,
            'vpc_id': instance.get('VpcId', ''),
            'subnet_id': instance.get('SubnetId', ''),
        }
    
    def get_instance(self, instance_id):
        """Get details for a specific instance."""
        try:
            response = self.ec2_client.describe_instances(
                InstanceIds=[instance_id]
            )
            if response['Reservations']:
                instance = response['Reservations'][0]['Instances'][0]
                return self._parse_instance(instance)
            return None
        except ClientError as e:
            if e.response['Error']['Code'] == 'InvalidInstanceID.NotFound':
                return None
            raise
    
    def get_running_instances(self):
        """Get all running instances."""
        return self.list_instances(filters=[
            {'Name': 'instance-state-name', 'Values': ['running']}
        ])
    
    def get_instances_by_tag(self, tag_key, tag_value):
        """Get instances with specific tag."""
        return self.list_instances(filters=[
            {'Name': f'tag:{tag_key}', 'Values': [tag_value]}
        ])
    
    def start_instance(self, instance_id, wait=False):
        """
        Start an EC2 instance.
        
        Args:
            instance_id: Instance ID to start
            wait: If True, wait for instance to be running
            
        Returns:
            True if successful
        """
        try:
            self.ec2_client.start_instances(InstanceIds=[instance_id])
            
            if wait:
                waiter = self.ec2_client.get_waiter('instance_running')
                waiter.wait(InstanceIds=[instance_id])
            
            return True
        except ClientError as e:
            print(f"Error starting instance: {e}")
            return False
    
    def stop_instance(self, instance_id, wait=False, force=False):
        """
        Stop an EC2 instance.
        
        Args:
            instance_id: Instance ID to stop
            wait: If True, wait for instance to be stopped
            force: If True, force stop
            
        Returns:
            True if successful
        """
        try:
            self.ec2_client.stop_instances(
                InstanceIds=[instance_id],
                Force=force
            )
            
            if wait:
                waiter = self.ec2_client.get_waiter('instance_stopped')
                waiter.wait(InstanceIds=[instance_id])
            
            return True
        except ClientError as e:
            print(f"Error stopping instance: {e}")
            return False
    
    def add_tags(self, instance_id, tags):
        """
        Add tags to an instance.
        
        Args:
            instance_id: Instance ID
            tags: Dict of tag key-value pairs
        """
        tag_list = [{'Key': k, 'Value': v} for k, v in tags.items()]
        self.ec2_client.create_tags(
            Resources=[instance_id],
            Tags=tag_list
        )
    
    def get_instance_status(self, instance_id):
        """Get detailed status checks for an instance."""
        try:
            response = self.ec2_client.describe_instance_status(
                InstanceIds=[instance_id],
                IncludeAllInstances=True
            )
            if response['InstanceStatuses']:
                status = response['InstanceStatuses'][0]
                return {
                    'state': status['InstanceState']['Name'],
                    'system_status': status.get('SystemStatus', {}).get('Status', 'N/A'),
                    'instance_status': status.get('InstanceStatus', {}).get('Status', 'N/A'),
                }
            return None
        except ClientError:
            return None


def format_instance_table(instances):
    """Format instances as a table."""
    if not instances:
        print("No instances found")
        return
    
    # Header
    print(f"{'ID':<20} {'Name':<25} {'Type':<12} {'State':<10} {'Private IP':<15}")
    print("-" * 85)
    
    # Rows
    for inst in instances:
        print(
            f"{inst['id']:<20} "
            f"{inst['name'][:24]:<25} "
            f"{inst['type']:<12} "
            f"{inst['state']:<10} "
            f"{inst['private_ip']:<15}"
        )


# Test the EC2 manager
if __name__ == "__main__":
    print("=== EC2 Manager Test ===\n")
    
    manager = EC2Manager()
    
    # List all instances
    print("All Instances:")
    instances = manager.list_instances()
    format_instance_table(instances)
    
    # Running instances only
    print("\nRunning Instances:")
    running = manager.get_running_instances()
    format_instance_table(running)
    
    # Summary
    print(f"\nSummary:")
    print(f"  Total instances: {len(instances)}")
    print(f"  Running: {len([i for i in instances if i['state'] == 'running'])}")
    print(f"  Stopped: {len([i for i in instances if i['state'] == 'stopped'])}")
```

---

## Exercise 2: Multi-Region Instance Report

Create `week-4/project/ec2_report.py`:

```python
"""
EC2 Multi-Region Report
Generate reports across all regions
"""
import boto3
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from ec2_manager import EC2Manager

def get_all_regions():
    """Get list of all EC2 regions."""
    ec2 = boto3.client('ec2')
    response = ec2.describe_regions()
    return [r['RegionName'] for r in response['Regions']]

def get_region_instances(region):
    """Get instances for a single region."""
    try:
        manager = EC2Manager(region_name=region)
        instances = manager.list_instances()
        return {
            'region': region,
            'success': True,
            'instances': instances,
            'count': len(instances)
        }
    except Exception as e:
        return {
            'region': region,
            'success': False,
            'error': str(e),
            'instances': [],
            'count': 0
        }

def generate_multi_region_report(regions=None, parallel=True):
    """
    Generate EC2 report across multiple regions.
    
    Args:
        regions: List of regions (default: all regions)
        parallel: If True, query regions in parallel
        
    Returns:
        Report dictionary
    """
    regions = regions or get_all_regions()
    results = []
    
    if parallel:
        with ThreadPoolExecutor(max_workers=10) as executor:
            futures = {
                executor.submit(get_region_instances, region): region
                for region in regions
            }
            for future in as_completed(futures):
                results.append(future.result())
    else:
        for region in regions:
            results.append(get_region_instances(region))
    
    # Sort by region name
    results.sort(key=lambda x: x['region'])
    
    # Calculate totals
    total_instances = sum(r['count'] for r in results)
    total_running = sum(
        len([i for i in r['instances'] if i['state'] == 'running'])
        for r in results
    )
    total_stopped = sum(
        len([i for i in r['instances'] if i['state'] == 'stopped'])
        for r in results
    )
    
    return {
        'generated_at': datetime.now().isoformat(),
        'regions_scanned': len(regions),
        'total_instances': total_instances,
        'total_running': total_running,
        'total_stopped': total_stopped,
        'by_region': results
    }

def print_report(report):
    """Print formatted report."""
    print("=" * 60)
    print("EC2 MULTI-REGION REPORT")
    print(f"Generated: {report['generated_at']}")
    print("=" * 60)
    
    print(f"\nSummary:")
    print(f"  Regions scanned: {report['regions_scanned']}")
    print(f"  Total instances: {report['total_instances']}")
    print(f"  Running: {report['total_running']}")
    print(f"  Stopped: {report['total_stopped']}")
    
    print(f"\nBy Region:")
    print(f"{'Region':<20} {'Total':<8} {'Running':<8} {'Stopped':<8}")
    print("-" * 50)
    
    for region_data in report['by_region']:
        if not region_data['success']:
            print(f"{region_data['region']:<20} ERROR: {region_data['error']}")
            continue
        
        instances = region_data['instances']
        running = len([i for i in instances if i['state'] == 'running'])
        stopped = len([i for i in instances if i['state'] == 'stopped'])
        
        if region_data['count'] > 0:
            print(
                f"{region_data['region']:<20} "
                f"{region_data['count']:<8} "
                f"{running:<8} "
                f"{stopped:<8}"
            )
    
    # Instance details
    print(f"\nInstance Details:")
    for region_data in report['by_region']:
        if not region_data['success'] or not region_data['instances']:
            continue
        
        print(f"\n  {region_data['region']}:")
        for inst in region_data['instances']:
            print(
                f"    {inst['id']} | {inst['name'][:20]:<20} | "
                f"{inst['type']:<12} | {inst['state']}"
            )

def export_report_csv(report, filepath):
    """Export report to CSV."""
    import csv
    
    with open(filepath, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([
            'Region', 'Instance ID', 'Name', 'Type', 'State',
            'Private IP', 'Public IP', 'Launch Time'
        ])
        
        for region_data in report['by_region']:
            if not region_data['success']:
                continue
            for inst in region_data['instances']:
                writer.writerow([
                    region_data['region'],
                    inst['id'],
                    inst['name'],
                    inst['type'],
                    inst['state'],
                    inst['private_ip'],
                    inst['public_ip'],
                    inst['launch_time'].isoformat() if inst['launch_time'] else ''
                ])
    
    print(f"Report exported to {filepath}")


# Run the report
if __name__ == "__main__":
    print("Generating multi-region EC2 report...\n")
    
    # For faster testing, limit to a few regions
    test_regions = ['us-east-1', 'us-west-2', 'eu-west-1']
    
    report = generate_multi_region_report(regions=test_regions)
    print_report(report)
    
    # Export to CSV
    # export_report_csv(report, 'ec2_report.csv')
```

---

## Exercise 3: Instance Cost Estimator

Create `week-4/project/ec2_costs.py`:

```python
"""
EC2 Cost Estimator
Estimate running costs based on instance types
"""
from ec2_manager import EC2Manager

# Simplified pricing (us-east-1, on-demand, Linux)
# In production, use AWS Price List API
INSTANCE_PRICES = {
    't2.micro': 0.0116,
    't2.small': 0.023,
    't2.medium': 0.0464,
    't2.large': 0.0928,
    't3.micro': 0.0104,
    't3.small': 0.0208,
    't3.medium': 0.0416,
    't3.large': 0.0832,
    'm5.large': 0.096,
    'm5.xlarge': 0.192,
    'm5.2xlarge': 0.384,
    'c5.large': 0.085,
    'c5.xlarge': 0.17,
    'r5.large': 0.126,
    'r5.xlarge': 0.252,
}

def estimate_instance_cost(instance_type, hours=730):
    """
    Estimate cost for an instance type.
    
    Args:
        instance_type: EC2 instance type
        hours: Hours to estimate (default: 730 = ~1 month)
        
    Returns:
        Estimated cost in USD
    """
    hourly_rate = INSTANCE_PRICES.get(instance_type, 0)
    return hourly_rate * hours

def estimate_fleet_cost(instances, hours=730):
    """
    Estimate cost for a fleet of instances.
    
    Args:
        instances: List of instance dicts from EC2Manager
        hours: Hours to estimate
        
    Returns:
        Cost breakdown dict
    """
    breakdown = {}
    total = 0
    unknown_types = set()
    
    for inst in instances:
        if inst['state'] != 'running':
            continue
        
        inst_type = inst['type']
        cost = estimate_instance_cost(inst_type, hours)
        
        if cost == 0:
            unknown_types.add(inst_type)
        
        if inst_type not in breakdown:
            breakdown[inst_type] = {
                'count': 0,
                'hourly_rate': INSTANCE_PRICES.get(inst_type, 0),
                'total_cost': 0
            }
        
        breakdown[inst_type]['count'] += 1
        breakdown[inst_type]['total_cost'] += cost
        total += cost
    
    return {
        'hours': hours,
        'total_cost': total,
        'by_type': breakdown,
        'unknown_types': list(unknown_types)
    }

def print_cost_report(cost_data):
    """Print formatted cost report."""
    print("=" * 60)
    print("EC2 COST ESTIMATE")
    print(f"Period: {cost_data['hours']} hours (~{cost_data['hours']/730:.1f} months)")
    print("=" * 60)
    
    print(f"\n{'Instance Type':<15} {'Count':<8} {'$/hr':<10} {'Total':<12}")
    print("-" * 50)
    
    for inst_type, data in sorted(cost_data['by_type'].items()):
        print(
            f"{inst_type:<15} "
            f"{data['count']:<8} "
            f"${data['hourly_rate']:<9.4f} "
            f"${data['total_cost']:<11.2f}"
        )
    
    print("-" * 50)
    print(f"{'TOTAL':<15} {'':<8} {'':<10} ${cost_data['total_cost']:<11.2f}")
    
    if cost_data['unknown_types']:
        print(f"\nWarning: Unknown instance types (not included in estimate):")
        for t in cost_data['unknown_types']:
            print(f"  - {t}")


# Run cost estimation
if __name__ == "__main__":
    print("=== EC2 Cost Estimator ===\n")
    
    manager = EC2Manager()
    instances = manager.list_instances()
    
    # Monthly estimate
    cost_data = estimate_fleet_cost(instances, hours=730)
    print_cost_report(cost_data)
    
    # Daily estimate
    print("\n--- Daily Estimate ---")
    daily_cost = estimate_fleet_cost(instances, hours=24)
    print(f"Daily cost: ${daily_cost['total_cost']:.2f}")
```

---

## Key Takeaways

1. Use paginators for `describe_instances` (handles large fleets)
2. Filter instances server-side with `Filters` parameter
3. Use waiters for state changes (start, stop, terminate)
4. Parse tags into a dictionary for easier access
5. Multi-region queries benefit from parallel execution
6. Always handle `ClientError` for missing resources

---

## Tomorrow's Preview

Day 3: S3 operations. We'll list buckets, manage objects, and generate reports.

---

*Run the EC2 manager against your account. See what instances you have.*
