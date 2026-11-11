# Week 4, Day 1: boto3 Basics - Connecting to AWS

**Goal**: Set up boto3 and make your first AWS API calls.

---

## Before You Run Anything This Week

Week 4 makes **live calls against a real AWS account**, and some later exercises start, stop, and delete resources.

- **Cost**: list/describe calls are free, but anything you create or start can bill you. Use an account you own, keep to the free tier, and check the Billing console when you finish.
- **Permissions**: do not learn with an admin user. Create an IAM user or role scoped to the services in this week (EC2 and S3 read, plus the specific write actions a day asks for) and remove it when you are done.
- **Credentials**: `aws configure` or environment variables only. Never paste keys into a script or commit them.
- **Blast radius**: run against a sandbox account or a region with nothing in it. Read any `start_`/`stop_`/`delete_` call twice before running it.

---

## The Concept (5 min)

boto3 is the AWS SDK for Python. It lets you interact with AWS services programmatically.

```bash
pip install boto3
```

**Two interfaces**:
- **Client**: Low-level, maps 1:1 to AWS API
- **Resource**: High-level, object-oriented (not available for all services)

```python
import boto3

# Client interface
ec2_client = boto3.client('ec2')
response = ec2_client.describe_instances()

# Resource interface
ec2_resource = boto3.resource('ec2')
for instance in ec2_resource.instances.all():
    print(instance.id)
```

---

## Authentication

boto3 looks for credentials in this order:
1. Explicit parameters in code (avoid for security)
2. Environment variables (`AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`)
3. Shared credentials file (`~/.aws/credentials`)
4. IAM role (on EC2, Lambda, etc.)

**Best practice**: Use AWS CLI to configure credentials:
```bash
aws configure
# Enter: Access Key ID, Secret Access Key, Region, Output format
```

This creates `~/.aws/credentials` and `~/.aws/config`.

---

## Exercise 1: Basic Connection

Create `week-4/project/aws_basics.py`:

```python
"""
AWS boto3 Basics
Verify connection and explore basic operations
"""
import boto3
from botocore.exceptions import ClientError, NoCredentialsError

def check_credentials():
    """Verify AWS credentials are configured."""
    try:
        sts = boto3.client('sts')
        identity = sts.get_caller_identity()
        print("AWS Credentials Valid")
        print(f"  Account: {identity['Account']}")
        print(f"  User ARN: {identity['Arn']}")
        return True
    except NoCredentialsError:
        print("ERROR: No AWS credentials found")
        print("Run 'aws configure' to set up credentials")
        return False
    except ClientError as e:
        print(f"ERROR: {e}")
        return False

def list_regions():
    """List all available AWS regions."""
    ec2 = boto3.client('ec2')
    regions = ec2.describe_regions()
    
    print("\nAvailable Regions:")
    for region in regions['Regions']:
        print(f"  {region['RegionName']}")
    
    return [r['RegionName'] for r in regions['Regions']]

def get_account_summary():
    """Get IAM account summary."""
    try:
        iam = boto3.client('iam')
        summary = iam.get_account_summary()
        
        print("\nAccount Summary:")
        for key, value in summary['SummaryMap'].items():
            print(f"  {key}: {value}")
        
        return summary['SummaryMap']
    except ClientError as e:
        print(f"Could not get account summary: {e}")
        return None

def create_session(profile_name=None, region_name=None):
    """
    Create a boto3 session with optional profile and region.
    
    Args:
        profile_name: AWS profile from ~/.aws/credentials
        region_name: AWS region (e.g., 'us-east-1')
        
    Returns:
        boto3.Session object
    """
    return boto3.Session(
        profile_name=profile_name,
        region_name=region_name
    )


if __name__ == "__main__":
    print("=== AWS boto3 Connection Test ===\n")
    
    if check_credentials():
        list_regions()
        get_account_summary()
```

---

## Exercise 2: Working with Sessions

Create `week-4/project/aws_session.py`:

```python
"""
AWS Session Management
Handle multiple profiles and regions
"""
import boto3
from botocore.exceptions import ClientError, ProfileNotFound

class AWSSession:
    """Manage AWS sessions with multiple profiles/regions."""
    
    def __init__(self, profile_name=None, region_name=None):
        """
        Initialize AWS session.
        
        Args:
            profile_name: AWS profile name (from ~/.aws/credentials)
            region_name: AWS region (e.g., 'us-east-1')
        """
        self.profile_name = profile_name
        self.region_name = region_name or 'us-east-1'
        self._session = None
        self._clients = {}
        self._resources = {}
    
    @property
    def session(self):
        """Get or create boto3 session."""
        if self._session is None:
            try:
                self._session = boto3.Session(
                    profile_name=self.profile_name,
                    region_name=self.region_name
                )
            except ProfileNotFound:
                raise ValueError(f"AWS profile '{self.profile_name}' not found")
        return self._session
    
    def client(self, service_name):
        """
        Get a boto3 client for a service.
        
        Args:
            service_name: AWS service (e.g., 'ec2', 's3', 'lambda')
            
        Returns:
            boto3 client
        """
        if service_name not in self._clients:
            self._clients[service_name] = self.session.client(service_name)
        return self._clients[service_name]
    
    def resource(self, service_name):
        """
        Get a boto3 resource for a service.
        
        Args:
            service_name: AWS service (e.g., 'ec2', 's3')
            
        Returns:
            boto3 resource
        """
        if service_name not in self._resources:
            self._resources[service_name] = self.session.resource(service_name)
        return self._resources[service_name]
    
    def get_identity(self):
        """Get current AWS identity."""
        sts = self.client('sts')
        return sts.get_caller_identity()
    
    def switch_region(self, region_name):
        """Switch to a different region."""
        self.region_name = region_name
        self._session = None
        self._clients = {}
        self._resources = {}
    
    def __repr__(self):
        return f"AWSSession(profile={self.profile_name}, region={self.region_name})"


class MultiRegionClient:
    """Execute operations across multiple regions."""
    
    def __init__(self, profile_name=None, regions=None):
        """
        Initialize multi-region client.
        
        Args:
            profile_name: AWS profile name
            regions: List of regions (default: all regions)
        """
        self.profile_name = profile_name
        self.regions = regions or self._get_all_regions()
    
    def _get_all_regions(self):
        """Get list of all AWS regions."""
        ec2 = boto3.client('ec2')
        response = ec2.describe_regions()
        return [r['RegionName'] for r in response['Regions']]
    
    def execute(self, service_name, method_name, **kwargs):
        """
        Execute a method across all regions.
        
        Args:
            service_name: AWS service name
            method_name: Method to call
            **kwargs: Arguments for the method
            
        Returns:
            Dict of region -> result
        """
        results = {}
        
        for region in self.regions:
            try:
                session = AWSSession(
                    profile_name=self.profile_name,
                    region_name=region
                )
                client = session.client(service_name)
                method = getattr(client, method_name)
                results[region] = {
                    'success': True,
                    'data': method(**kwargs)
                }
            except ClientError as e:
                results[region] = {
                    'success': False,
                    'error': str(e)
                }
        
        return results


# Test the session management
if __name__ == "__main__":
    print("=== AWS Session Management Test ===\n")
    
    # Basic session
    session = AWSSession()
    print(f"Session: {session}")
    
    try:
        identity = session.get_identity()
        print(f"Account: {identity['Account']}")
        print(f"ARN: {identity['Arn']}")
    except Exception as e:
        print(f"Error: {e}")
    
    # Multi-region example (limited regions for speed)
    print("\n--- Multi-Region Test ---")
    multi = MultiRegionClient(regions=['us-east-1', 'us-west-2', 'eu-west-1'])
    
    # This would list VPCs in each region
    # results = multi.execute('ec2', 'describe_vpcs')
    # for region, result in results.items():
    #     if result['success']:
    #         vpc_count = len(result['data']['Vpcs'])
    #         print(f"  {region}: {vpc_count} VPCs")
```

---

## Exercise 3: Error Handling

Create `week-4/project/aws_errors.py`:

```python
"""
AWS Error Handling
Proper exception handling for boto3 operations
"""
import boto3
from botocore.exceptions import (
    ClientError,
    NoCredentialsError,
    PartialCredentialsError,
    EndpointConnectionError,
    ConnectTimeoutError,
    ReadTimeoutError,
)

class AWSError(Exception):
    """Base exception for AWS operations."""
    pass

class AWSAuthError(AWSError):
    """Authentication/authorization error."""
    pass

class AWSNotFoundError(AWSError):
    """Resource not found."""
    pass

class AWSLimitError(AWSError):
    """Rate limit or quota exceeded."""
    pass

class AWSConnectionError(AWSError):
    """Connection error."""
    pass

def handle_aws_error(func):
    """
    Decorator to handle common AWS errors.
    
    Converts boto3 exceptions to custom exceptions with better messages.
    """
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except NoCredentialsError:
            raise AWSAuthError("No AWS credentials found. Run 'aws configure'.")
        except PartialCredentialsError:
            raise AWSAuthError("Incomplete AWS credentials. Check your configuration.")
        except EndpointConnectionError as e:
            raise AWSConnectionError(f"Could not connect to AWS endpoint: {e}")
        except (ConnectTimeoutError, ReadTimeoutError) as e:
            raise AWSConnectionError(f"AWS request timed out: {e}")
        except ClientError as e:
            error_code = e.response['Error']['Code']
            error_message = e.response['Error']['Message']
            
            # Map common error codes
            if error_code in ['AccessDenied', 'UnauthorizedAccess']:
                raise AWSAuthError(f"Access denied: {error_message}")
            elif error_code in ['ResourceNotFoundException', 'NoSuchBucket', 'NoSuchKey']:
                raise AWSNotFoundError(f"Resource not found: {error_message}")
            elif error_code in ['Throttling', 'RequestLimitExceeded', 'TooManyRequestsException']:
                raise AWSLimitError(f"Rate limit exceeded: {error_message}")
            else:
                raise AWSError(f"AWS error ({error_code}): {error_message}")
    
    return wrapper

@handle_aws_error
def safe_describe_instances(region='us-east-1'):
    """Safely describe EC2 instances with error handling."""
    ec2 = boto3.client('ec2', region_name=region)
    return ec2.describe_instances()

@handle_aws_error
def safe_list_buckets():
    """Safely list S3 buckets with error handling."""
    s3 = boto3.client('s3')
    return s3.list_buckets()

def retry_with_backoff(func, max_retries=3, base_delay=1):
    """
    Retry a function with exponential backoff.
    
    Args:
        func: Function to retry
        max_retries: Maximum number of retries
        base_delay: Initial delay in seconds
        
    Returns:
        Function result
    """
    import time
    
    last_exception = None
    
    for attempt in range(max_retries):
        try:
            return func()
        except AWSLimitError as e:
            last_exception = e
            if attempt < max_retries - 1:
                delay = base_delay * (2 ** attempt)
                print(f"Rate limited. Retrying in {delay}s...")
                time.sleep(delay)
        except AWSConnectionError as e:
            last_exception = e
            if attempt < max_retries - 1:
                delay = base_delay * (2 ** attempt)
                print(f"Connection error. Retrying in {delay}s...")
                time.sleep(delay)
    
    raise last_exception


# Test error handling
if __name__ == "__main__":
    print("=== AWS Error Handling Test ===\n")
    
    # Test with valid credentials
    try:
        response = safe_list_buckets()
        bucket_count = len(response['Buckets'])
        print(f"Found {bucket_count} S3 buckets")
    except AWSAuthError as e:
        print(f"Auth error: {e}")
    except AWSError as e:
        print(f"AWS error: {e}")
    
    # Test with retry
    print("\n--- Retry Test ---")
    try:
        result = retry_with_backoff(safe_list_buckets)
        print("Success with retry")
    except AWSError as e:
        print(f"Failed after retries: {e}")
```

---

## Common boto3 Patterns

```python
import boto3

# Pagination (for large result sets)
ec2 = boto3.client('ec2')
paginator = ec2.get_paginator('describe_instances')

for page in paginator.paginate():
    for reservation in page['Reservations']:
        for instance in reservation['Instances']:
            print(instance['InstanceId'])

# Waiters (wait for state changes)
ec2 = boto3.client('ec2')
waiter = ec2.get_waiter('instance_running')
waiter.wait(InstanceIds=['i-1234567890abcdef0'])
print("Instance is now running")

# Filtering
ec2 = boto3.client('ec2')
response = ec2.describe_instances(
    Filters=[
        {'Name': 'instance-state-name', 'Values': ['running']},
        {'Name': 'tag:Environment', 'Values': ['production']}
    ]
)
```

---

## Key Takeaways

1. Use `aws configure` to set up credentials (never hardcode)
2. Client = low-level API, Resource = high-level objects
3. Sessions let you manage multiple profiles/regions
4. Always handle `ClientError` and check error codes
5. Use paginators for large result sets
6. Use waiters for async operations

---

## Tomorrow's Preview

Day 2: EC2 operations. We'll list, filter, and manage EC2 instances.

---

*Run the connection test. Make sure your credentials work before proceeding.*
