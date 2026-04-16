
from datetime import datetime
from odoo import models, fields, api

class Printer(models.Model):
    _name = 'noetics_mps.printer'
    _description = 'Printer'
    _rec_name = 'name'

    name = fields.Char(string='Name', required=True)
    serial_number = fields.Char(string='Serial Number', required=True)
    customer_id = fields.Many2one('res.partner', string='Customer', required=False)
    black_rate = fields.Float(string='Black Rate', required=True)
    color_rate = fields.Float(string='Color Rate', required=True)

    _sql_constraints = [
        ('unique_serial_number', 'unique(serial_number)', 'Serial Number must be unique!')
    ]

    meter_reading_ids = fields.One2many('noetics_mps.meter_reading', 'printer_id', string='Meter Readings')
    current_month_black_usage = fields.Integer(string='Black Usage (This Month)', compute='_compute_current_month_usage', store=False)
    current_month_color_usage = fields.Integer(string='Color Usage (This Month)', compute='_compute_current_month_usage', store=False)

    current_month_black_cost = fields.Float(string='Black Cost (This Month)', compute='_compute_current_month_billing')
    current_month_color_cost = fields.Float(string='Color Cost (This Month)', compute='_compute_current_month_billing')
    current_month_total_cost = fields.Float(string='Total Cost (This Month)', compute='_compute_current_month_billing')

    @api.depends('meter_reading_ids')
    def _compute_current_month_billing(self):
        today = datetime.today()
        for rec in self:
            billing_data = rec.prepare_billing_data(today.year, today.month)
            rec.current_month_black_cost = billing_data['black_cost']
            rec.current_month_color_cost = billing_data['color_cost']
            rec.current_month_total_cost = billing_data['total_cost']

    @api.depends('meter_reading_ids')
    def _compute_current_month_usage(self):
        today = datetime.today()
        for rec in self:
            usage = rec.get_monthly_usage(today.year, today.month)
            rec.current_month_black_usage = usage['black']
            rec.current_month_color_usage = usage['color']

    # fetch_and_import_meter_readings is inherited from api_integration.py

    def prepare_billing_data(self, year, month):
        """
        Prepare billing data for this printer for the given month.
        Returns a dict representing a mock invoice line.
        """
        usage = self.get_monthly_usage(year, month)
        black_cost = usage['black'] * self.black_rate
        color_cost = usage['color'] * self.color_rate
        return {
            'printer': self.name,
            'serial_number': self.serial_number,
            'month': f"{year}-{month:02d}",
            'black_usage': usage['black'],
            'color_usage': usage['color'],
            'black_cost': black_cost,
            'color_cost': color_cost,
            'total_cost': black_cost + color_cost,
        }

    def get_monthly_usage(self, year, month):
        """
        Compute monthly black and color usage for this printer.
        Usage = latest reading in month - previous reading in month
        Returns a dict: {'black': int, 'color': int}
        """
        self.ensure_one()
        readings = self.env['noetics_mps.meter_reading'].search([
            ('printer_id', '=', self.id),
            ('reading_date', '>=', f"{year}-{month:02d}-01 00:00:00"),
            ('reading_date', '<', f"{year}-{month+1 if month < 12 else 1:02d}-01 00:00:00" if month < 12 else f"{year+1}-01-01 00:00:00")
        ], order='reading_date asc')
        if not readings:
            return {'black': 0, 'color': 0}
        latest = readings[-1]
        previous = readings[0]
        black_usage = latest.black_count - previous.black_count if len(readings) > 1 else 0
        color_usage = latest.color_count - previous.color_count if len(readings) > 1 else 0
        return {'black': black_usage, 'color': color_usage}

class MeterReading(models.Model):
    _name = 'noetics_mps.meter_reading'
    _description = 'Meter Reading'
    _rec_name = 'printer_id'
    _order = 'reading_date desc'

    printer_id = fields.Many2one('noetics_mps.printer', string='Printer', required=True, ondelete='cascade')
    reading_date = fields.Datetime(string='Reading Date', required=True)
    black_count = fields.Integer(string='Black Count', required=True)
    color_count = fields.Integer(string='Color Count', required=True)
    source = fields.Selection([
        ('api', 'API'),
        ('manual', 'Manual')
    ], string='Source', required=True, default='api')

    _sql_constraints = [
        ('unique_reading', 'unique(printer_id, reading_date)', 'Duplicate reading for this printer and date!')
    ]
