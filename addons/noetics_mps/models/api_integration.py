from odoo import models, api, fields
import logging
import requests
from datetime import datetime

_logger = logging.getLogger(__name__)

class Printer(models.Model):
    _inherit = 'noetics_mps.printer'

    def fetch_and_import_meter_readings(self, *args, **kwargs):
        """
        Fetch meter readings from the mock API and import them into Odoo.
        """
        api_url = 'http://mock_api/meters.json'
        try:
            _logger.info('Attempting to fetch meter readings from %s', api_url)
            response = requests.get(api_url, timeout=10)
            response.raise_for_status()
            data = response.json()
        except Exception as e:
            _logger.error('Failed to fetch meter readings: %s', str(e))
            return

        for entry in data:
            serial = entry.get('serial')
            timestamp = entry.get('timestamp')
            black = entry.get('black')
            color = entry.get('color')
            printer = self.search([('serial_number', '=', serial)], limit=1)
            if not printer:
                _logger.warning('No printer found for serial: %s', serial)
                continue
            
            # Format timestamp string from ISO8601 to Odoo Datetime format
            if timestamp:
                timestamp = timestamp.replace('T', ' ').replace('Z', '')
                
            reading_date = fields.Datetime.from_string(timestamp)
            existing = self.env['noetics_mps.meter_reading'].search([
                ('printer_id', '=', printer.id),
                ('reading_date', '=', reading_date)
            ], limit=1)
            if existing:
                _logger.info('Duplicate reading for printer %s at %s, skipping.', serial, timestamp)
                continue
            self.env['noetics_mps.meter_reading'].create({
                'printer_id': printer.id,
                'reading_date': reading_date,
                'black_count': black,
                'color_count': color,
                'source': 'api',
            })
            _logger.info('Imported meter reading for printer %s at %s', serial, timestamp)
