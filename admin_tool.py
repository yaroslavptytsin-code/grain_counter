"""
Administrator Tool for User Management
Copyright (c) 2025 Grain Counter Research Application. All rights reserved.

This tool allows administrators to manage user accounts and credentials.
"""

import sys
import getpass
from auth_system import AuthSystem
from datetime import datetime


class AdminTool:
    """Interactive administrative tool for user management."""
    
    COPYRIGHT = "Copyright (c) 2025 Grain Counter Research Application"
    
    def __init__(self):
        self.auth = AuthSystem()
        self.running = False
    
    def print_header(self):
        """Print application header."""
        print("\n" + "="*70)
        print("GRAIN COUNTER - ADMINISTRATOR TOOL")
        print(self.COPYRIGHT)
        print("="*70 + "\n")
    
    def login(self) -> bool:
        """Administrator login."""
        print("Administrator Login")
        print("-"*40)
        
        max_attempts = 3
        attempts = 0
        
        while attempts < max_attempts:
            username = input("Username: ").strip()
            password = getpass.getpass("Password: ")
            
            if self.auth.authenticate(username, password):
                if not self.auth.is_admin():
                    print("\n[ERROR] You must be an administrator to use this tool.\n")
                    self.auth.logout()
                    return False
                
                print(f"\n[OK] Welcome, {self.auth.current_user}!\n")
                
                # Check if password must be changed
                if self.auth.must_change_password():
                    print("*** You must change your password before continuing. ***\n")
                    self.change_own_password()
                
                return True
            else:
                attempts += 1
                remaining = max_attempts - attempts
                if remaining > 0:
                    print(f"[ERROR] Invalid credentials. {remaining} attempt(s) remaining.\n")
                else:
                    print("[ERROR] Too many failed attempts. Exiting.\n")
        
        return False
    
    def show_menu(self):
        """Display the main menu."""
        print("\n" + "="*70)
        print("ADMIN MENU")
        print("="*70)
        print("1. List all users")
        print("2. Create new user")
        print("3. Reset user password")
        print("4. Delete user")
        print("5. View user details")
        print("6. Change my password")
        print("7. Logout and exit")
        print("="*70)
    
    def list_users(self):
        """List all users."""
        users = self.auth.list_users()
        
        if not users:
            print("\nNo users found.")
            return
        
        print("\n" + "="*70)
        print("USER LIST")
        print("="*70)
        print(f"{'Username':<15} {'Full Name':<20} {'Role':<10} {'Status':<10}")
        print("-"*70)
        
        for user in users:
            status = "Active" if user['active'] else "Disabled"
            print(f"{user['username']:<15} {user['full_name']:<20} "
                  f"{user['role']:<10} {status:<10}")
        
        print("="*70)
        print(f"Total users: {len(users)}")
    
    def create_user(self):
        """Create a new user."""
        print("\n" + "-"*70)
        print("CREATE NEW USER")
        print("-"*70)
        
        username = input("Username (3+ characters): ").strip()
        if not username or len(username) < 3:
            print("[ERROR] Username must be at least 3 characters.")
            return
        
        full_name = input("Full name: ").strip()
        email = input("Email: ").strip()
        
        role = input("Role (admin/user) [user]: ").strip().lower()
        if role not in ['admin', 'user']:
            role = 'user'
        
        password = getpass.getpass("Password (6+ characters): ")
        password_confirm = getpass.getpass("Confirm password: ")
        
        if password != password_confirm:
            print("[ERROR] Passwords do not match.")
            return
        
        if len(password) < 6:
            print("[ERROR] Password must be at least 6 characters.")
            return
        
        if self.auth.create_user(username, password, role, full_name, email):
            print(f"\n[OK] User '{username}' created successfully!")
            print(f"     Role: {role}")
            print(f"     Name: {full_name}")
            print(f"     Email: {email}")
    
    def reset_password(self):
        """Reset a user's password."""
        print("\n" + "-"*70)
        print("RESET USER PASSWORD")
        print("-"*70)
        
        username = input("Username to reset: ").strip()
        
        if username == self.auth.current_user:
            print("[ERROR] Use 'Change my password' to change your own password.")
            return
        
        new_password = getpass.getpass("New password (6+ characters): ")
        new_password_confirm = getpass.getpass("Confirm new password: ")
        
        if new_password != new_password_confirm:
            print("[ERROR] Passwords do not match.")
            return
        
        if self.auth.reset_password(username, new_password):
            print(f"\n[OK] Password reset for user '{username}'.")
            print("     User will be prompted to change password on next login.")
    
    def delete_user(self):
        """Delete a user."""
        print("\n" + "-"*70)
        print("DELETE USER")
        print("-"*70)
        print("WARNING: This action cannot be undone!")
        
        username = input("Username to delete: ").strip()
        
        if username == self.auth.current_user:
            print("[ERROR] Cannot delete your own account.")
            return
        
        confirm = input(f"Are you sure you want to delete '{username}'? (yes/no): ").strip().lower()
        
        if confirm == 'yes':
            if self.auth.delete_user(username):
                print(f"\n[OK] User '{username}' deleted successfully.")
        else:
            print("Deletion cancelled.")
    
    def view_user_details(self):
        """View detailed information about a user."""
        print("\n" + "-"*70)
        print("VIEW USER DETAILS")
        print("-"*70)
        
        username = input("Username: ").strip()
        
        if username not in self.auth.users:
            print(f"[ERROR] User '{username}' not found.")
            return
        
        user = self.auth.users[username]
        
        print("\n" + "="*70)
        print(f"USER DETAILS: {username}")
        print("="*70)
        print(f"Full Name:    {user.get('full_name', 'N/A')}")
        print(f"Email:        {user.get('email', 'N/A')}")
        print(f"Role:         {user['role']}")
        print(f"Status:       {'Active' if user.get('active', True) else 'Disabled'}")
        print(f"Created:      {user.get('created', 'N/A')}")
        print(f"Last Login:   {user.get('last_login', 'Never')}")
        print(f"Must Change Password: {user.get('must_change_password', False)}")
        print("="*70)
    
    def change_own_password(self):
        """Change the administrator's own password."""
        print("\n" + "-"*70)
        print("CHANGE MY PASSWORD")
        print("-"*70)
        
        old_password = getpass.getpass("Current password: ")
        new_password = getpass.getpass("New password (6+ characters): ")
        new_password_confirm = getpass.getpass("Confirm new password: ")
        
        if new_password != new_password_confirm:
            print("[ERROR] Passwords do not match.")
            return
        
        if self.auth.change_password(self.auth.current_user, old_password, new_password):
            print("\n[OK] Password changed successfully!")
    
    def run(self):
        """Run the admin tool."""
        self.print_header()
        
        if not self.login():
            print("Exiting.")
            sys.exit(1)
        
        self.running = True
        
        while self.running:
            self.show_menu()
            
            choice = input("\nSelect option (1-7): ").strip()
            
            if choice == '1':
                self.list_users()
            elif choice == '2':
                self.create_user()
            elif choice == '3':
                self.reset_password()
            elif choice == '4':
                self.delete_user()
            elif choice == '5':
                self.view_user_details()
            elif choice == '6':
                self.change_own_password()
            elif choice == '7':
                print("\nLogging out...")
                self.auth.logout()
                self.running = False
            else:
                print("\n[ERROR] Invalid option. Please select 1-7.")
            
            if self.running and choice != '7':
                input("\nPress Enter to continue...")
        
        print("\n" + "="*70)
        print("Thank you for using Grain Counter Admin Tool")
        print(self.COPYRIGHT)
        print("="*70 + "\n")


def main():
    """Main entry point."""
    try:
        admin_tool = AdminTool()
        admin_tool.run()
    except KeyboardInterrupt:
        print("\n\nInterrupted by user. Exiting.")
        sys.exit(0)
    except Exception as e:
        print(f"\n[ERROR] An unexpected error occurred: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()

