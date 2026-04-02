import unittest
from test_class import BankAccount, InsufficeintFundsError


class TestBankAccount(unittest.TestCase):
    """Test cases for BankAccount class."""

    def test_init_default_balance(self):
        """Test that default balance is 0."""
        account = BankAccount()
        self.assertEqual(account.get_balance(), 0)

    def test_init_with_initial_balance(self):
        """Test initialization with a specific balance."""
        account = BankAccount(100)
        self.assertEqual(account.get_balance(), 100)

    def test_init_with_negative_balance_raises_error(self):
        """Test that negative initial balance raises ValueError."""
        with self.assertRaises(ValueError) as context:
            BankAccount(-50)
        self.assertEqual(str(context.exception), "Initial balance cannot be negative.")

    def test_deposit_positive_amount(self):
        """Test depositing a positive amount."""
        account = BankAccount(100)
        account.deposit(50)
        self.assertEqual(account.get_balance(), 150)

    def test_deposit_zero_raises_error(self):
        """Test that depositing zero raises ValueError."""
        account = BankAccount(100)
        with self.assertRaises(ValueError) as context:
            account.deposit(0)
        self.assertEqual(str(context.exception), "Deposit amount must be positive.")

    def test_deposit_negative_amount_raises_error(self):
        """Test that depositing a negative amount raises ValueError."""
        account = BankAccount(100)
        with self.assertRaises(ValueError) as context:
            account.deposit(-10)
        self.assertEqual(str(context.exception), "Deposit amount must be positive.")

    def test_withdraw_positive_amount(self):
        """Test withdrawing a positive amount."""
        account = BankAccount(100)
        account.withdraw(30)
        self.assertEqual(account.get_balance(), 70)

    def test_withdraw_zero_raises_error(self):
        """Test that withdrawing zero raises ValueError."""
        account = BankAccount(100)
        with self.assertRaises(ValueError) as context:
            account.withdraw(0)
        self.assertEqual(str(context.exception), "Withdrawal amount must be positive.")

    def test_withdraw_negative_amount_raises_error(self):
        """Test that withdrawing a negative amount raises ValueError."""
        account = BankAccount(100)
        with self.assertRaises(ValueError) as context:
            account.withdraw(-20)
        self.assertEqual(str(context.exception), "Withdrawal amount must be positive.")

    def test_withdraw_insufficient_funds_raises_error(self):
        """Test that withdrawing more than balance raises InsufficeintFundsError."""
        account = BankAccount(50)
        with self.assertRaises(InsufficeintFundsError) as context:
            account.withdraw(100)
        self.assertEqual(str(context.exception), "Insufficient funds.")

    def test_withdraw_exact_balance(self):
        """Test withdrawing exact balance amount."""
        account = BankAccount(100)
        account.withdraw(100)
        self.assertEqual(account.get_balance(), 0)

    def test_multiple_operations(self):
        """Test multiple deposit and withdraw operations."""
        account = BankAccount(100)
        account.deposit(50)
        account.withdraw(30)
        account.deposit(20)
        account.withdraw(10)
        self.assertEqual(account.get_balance(), 130)

    def test_get_balance(self):
        """Test get_balance method returns correct value."""
        account = BankAccount(200)
        self.assertEqual(account.get_balance(), 200)
        account.deposit(50)
        self.assertEqual(account.get_balance(), 250)


if __name__ == '__main__':
    unittest.main()