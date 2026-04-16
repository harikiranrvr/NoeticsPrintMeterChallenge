from odoo.tests import common
from odoo.tests.common import tagged


@tagged("post_install", "-at_install")

class TestNoeticsMPS(common.TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.partner = cls.env['res.partner'].create({'name': 'Test Customer'})
        cls.printer = cls.env['noetics_mps.printer'].create({
            'name': 'Test Printer',
            'serial_number': 'TEST123',
            'customer_id': cls.partner.id,
            'black_rate': 0.01,
            'color_rate': 0.05,
        })

    def test_import_logic_and_duplicates(self):
        MeterReading = self.env['noetics_mps.meter_reading']
        # Simulate API import
        vals = {
            'printer_id': self.printer.id,
            'reading_date': '2026-03-01 00:00:00',
            'black_count': 1000,
            'color_count': 200,
            'source': 'api',
        }
        reading1 = MeterReading.create(vals)
        # Try to create duplicate
        with self.assertRaises(Exception):
            with self.env.cr.savepoint():
                MeterReading.create(vals)

    def test_usage_calculation(self):
        MeterReading = self.env['noetics_mps.meter_reading']
        # Add two readings in the same month
        MeterReading.create({
            'printer_id': self.printer.id,
            'reading_date': '2026-04-01 00:00:00',
            'black_count': 1000,
            'color_count': 200,
            'source': 'manual',
        })
        MeterReading.create({
            'printer_id': self.printer.id,
            'reading_date': '2026-04-15 00:00:00',
            'black_count': 1200,
            'color_count': 250,
            'source': 'manual',
        })
        usage = self.printer.get_monthly_usage(2026, 4)
        self.assertEqual(usage['black'], 200)
        self.assertEqual(usage['color'], 50)
