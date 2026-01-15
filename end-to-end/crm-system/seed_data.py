#!/usr/bin/env python3
"""
Database seeding script for Customer Management System.

This script populates the database with sample customer records
for testing and demonstration purposes.
"""

import sys
from customer_management import CustomerManager, CustomerValidationError, CustomerDatabaseError

# Sample customer data
SAMPLE_CUSTOMERS = [
    {
        "customer_name": "Alice Johnson",
        "email": "alice.johnson@techcorp.com",
        "phone_number": "+1-555-0101",
        "address": "123 Innovation Drive, San Francisco, CA 94105",
        "credit_limit": 10000,
        "active_status": True,
        "remarks": "Enterprise customer - VIP support tier",
        "avatar_url": "https://example.com/avatars/alice.jpg"
    },
    {
        "customer_name": "Bob Martinez",
        "email": "bob.martinez@startup.io",
        "phone_number": "+1-555-0202",
        "address": "456 Startup Lane, Austin, TX 78701",
        "credit_limit": 5000,
        "active_status": True,
        "remarks": "Standard customer - monthly billing",
        "avatar_url": None
    },
    {
        "customer_name": "Catherine Lee",
        "email": "catherine.lee@consulting.com",
        "phone_number": "+44-20-7123-4567",
        "address": "789 Business Park, London, UK, EC1A 1BB",
        "credit_limit": 15000,
        "active_status": False,
        "remarks": "Account temporarily suspended - pending payment review",
        "avatar_url": "https://example.com/avatars/catherine.jpg"
    },
    {
        "customer_name": "David Chen",
        "email": "david.chen@dataworks.com",
        "phone_number": "+1-555-0303",
        "address": "321 Tech Boulevard, Seattle, WA 98101",
        "credit_limit": 8000,
        "active_status": True,
        "remarks": "New customer - referral from Alice Johnson",
        "avatar_url": "https://example.com/avatars/david.jpg"
    },
    {
        "customer_name": "Emma Wilson",
        "email": "emma.wilson@designstudio.com",
        "phone_number": "+1-555-0404",
        "address": "555 Creative Ave, Portland, OR 97201",
        "credit_limit": 3000,
        "active_status": True,
        "remarks": "Freelance designer - project-based billing",
        "avatar_url": None
    },
    {
        "customer_name": "Frank Thompson",
        "email": "frank.t@manufacturing.com",
        "phone_number": "+1-555-0505",
        "address": "789 Industrial Park, Detroit, MI 48201",
        "credit_limit": 20000,
        "active_status": True,
        "remarks": "Large enterprise account - quarterly reviews",
        "avatar_url": "https://example.com/avatars/frank.jpg"
    },
    {
        "customer_name": "Grace Kim",
        "email": "grace.kim@healthtech.io",
        "phone_number": "+1-555-0606",
        "address": "234 Medical Center Dr, Boston, MA 02101",
        "credit_limit": 12000,
        "active_status": True,
        "remarks": "Healthcare sector - compliance certified",
        "avatar_url": "https://example.com/avatars/grace.jpg"
    },
    {
        "customer_name": "Henry Rodriguez",
        "email": "henry.rodriguez@retail.com",
        "phone_number": "+1-555-0707",
        "address": "876 Commerce Street, Chicago, IL 60601",
        "credit_limit": 6000,
        "active_status": False,
        "remarks": "Seasonal customer - reactivate Q4",
        "avatar_url": None
    },
    {
        "customer_name": "Isabelle Dubois",
        "email": "isabelle.dubois@eurofinance.fr",
        "phone_number": "+33-1-4567-8901",
        "address": "45 Rue de la Paix, Paris, France 75002",
        "credit_limit": 25000,
        "active_status": True,
        "remarks": "International client - EUR currency preferred",
        "avatar_url": "https://example.com/avatars/isabelle.jpg"
    },
    {
        "customer_name": "James O'Brien",
        "email": "james.obrien@logistics.ie",
        "phone_number": "+353-1-234-5678",
        "address": "12 O'Connell Street, Dublin, Ireland D01 F5P2",
        "credit_limit": 9000,
        "active_status": True,
        "remarks": "Logistics partner - priority shipping required",
        "avatar_url": None
    }
]


def seed_database():
    """Seed the database with sample customer records."""
    
    print("=" * 70)
    print(" " * 20 + "Database Seeding Script")
    print("=" * 70)
    print()
    
    # Initialize customer manager
    customer_manager = CustomerManager()
    
    # Track results
    success_count = 0
    error_count = 0
    created_customers = []
    
    print(f"Creating {len(SAMPLE_CUSTOMERS)} sample customers...\n")
    
    for idx, customer_data in enumerate(SAMPLE_CUSTOMERS, 1):
        try:
            customer = customer_manager.create_customer(**customer_data)
            success_count += 1
            created_customers.append(customer)
            
            print(f"✓ [{idx}/{len(SAMPLE_CUSTOMERS)}] Created: {customer.customer_id} - {customer.customer_name}")
            
        except CustomerValidationError as e:
            error_count += 1
            print(f"✗ [{idx}/{len(SAMPLE_CUSTOMERS)}] Validation Error: {customer_data['customer_name']}")
            print(f"  Reason: {str(e)}")
            
        except CustomerDatabaseError as e:
            error_count += 1
            print(f"✗ [{idx}/{len(SAMPLE_CUSTOMERS)}] Database Error: {customer_data['customer_name']}")
            print(f"  Reason: {str(e)}")
            
        except Exception as e:
            error_count += 1
            print(f"✗ [{idx}/{len(SAMPLE_CUSTOMERS)}] Unexpected Error: {customer_data['customer_name']}")
            print(f"  Reason: {str(e)}")
    
    # Summary
    print()
    print("=" * 70)
    print("Seeding Summary")
    print("=" * 70)
    print(f"Total customers processed: {len(SAMPLE_CUSTOMERS)}")
    print(f"Successfully created:      {success_count}")
    print(f"Errors:                    {error_count}")
    print()
    
    if created_customers:
        print("Created Customer IDs:")
        for customer in created_customers:
            status_icon = "🟢" if customer.active_status else "🔴"
            print(f"  {status_icon} {customer.customer_id} - {customer.customer_name} (${customer.credit_limit:,})")
    
    print()
    print("=" * 70)
    
    # Show statistics
    if success_count > 0:
        active_count = sum(1 for c in created_customers if c.active_status)
        inactive_count = len(created_customers) - active_count
        total_credit = sum(c.credit_limit for c in created_customers)
        avg_credit = total_credit / len(created_customers) if created_customers else 0
        
        print("Database Statistics:")
        print(f"  Active customers:   {active_count}")
        print(f"  Inactive customers: {inactive_count}")
        print(f"  Total credit limit: ${total_credit:,}")
        print(f"  Average credit:     ${avg_credit:,.2f}")
        print("=" * 70)
    
    return success_count, error_count


def main():
    """Main function to run the seeding script."""
    
    try:
        success_count, error_count = seed_database()
        
        if error_count > 0:
            print(f"\n⚠️  Seeding completed with {error_count} error(s)")
            sys.exit(1)
        else:
            print("\n✅ Database seeding completed successfully!")
            sys.exit(0)
            
    except KeyboardInterrupt:
        print("\n\n❌ Seeding interrupted by user")
        sys.exit(130)
        
    except Exception as e:
        print(f"\n❌ Fatal error during seeding: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
