#!/usr/bin/env python3

import requests
import json
import csv
import argparse
import sys
from datetime import datetime
import time

class GoPhishAPI:
    def __init__(self, base_url, api_key):
        self.base_url = base_url.rstrip('/')
        self.api_key = api_key
        self.session = requests.Session()
        self.session.headers.update({
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        })
    
    def get_campaigns(self):
        response = self.session.get(f'{self.base_url}/api/campaigns/')
        return response.json()
    
    def create_campaign(self, campaign_data):
        response = self.session.post(f'{self.base_url}/api/campaigns/', json=campaign_data)
        return response.json()
    
    def launch_campaign(self, campaign_id):
        response = self.session.post(f'{self.base_url}/api/campaigns/{campaign_id}/launch')
        return response.json()
    
    def get_results(self, campaign_id):
        response = self.session.get(f'{self.base_url}/api/campaigns/{campaign_id}/results')
        return response.json()
    
    def import_targets(self, targets_data):
        response = self.session.post(f'{self.base_url}/api/import/group', json=targets_data)
        return response.json()

def parse_targets_csv(csv_file):
    targets = []
    with open(csv_file, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            targets.append({
                'email': row.get('email', ''),
                'first_name': row.get('first_name', ''),
                'last_name': row.get('last_name', ''),
                'position': row.get('position', ''),
                'department': row.get('department', '')
            })
    return targets

def create_campaign_config(template_id, page_id, group_id, campaign_name):
    return {
        'name': campaign_name,
        'template_id': template_id,
        'page_id': page_id,
        'url': 'https://phishing-simulation.company.com',
        'launch_date': datetime.now().isoformat(),
        'send_by_date': None,
        'groups': [group_id],
        'smtp_id': 1,
        'tracking_options': {
            'click_tracking': True,
            'open_tracking': True,
            'send_tracking': True
        }
    }

def main():
    parser = argparse.ArgumentParser(description='GoPhish Campaign Automation Tool')
    parser.add_argument('--config', required=True, help='Path to configuration file')
    parser.add_argument('--import-targets', help='Path to CSV file with target emails')
    parser.add_argument('--launch-campaign', help='Campaign ID to launch')
    parser.add_argument('--get-results', help='Campaign ID to get results for')
    
    args = parser.parse_args()
    
    try:
        with open(args.config, 'r') as f:
            config = json.load(f)
    except FileNotFoundError:
        print(f"Configuration file {args.config} not found")
        sys.exit(1)
    
    gophish = GoPhishAPI(config['gophish_url'], config['api_key'])
    
    if args.import_targets:
        print(f"Importing targets from {args.import_targets}")
        targets = parse_targets_csv(args.import_targets)
        
        group_data = {
            'name': f'Targets_{datetime.now().strftime("%Y%m%d_%H%M%S")}',
            'targets': targets
        }
        
        result = gophish.import_targets(group_data)
        print(f"Imported {len(targets)} targets. Group ID: {result.get('id')}")
    
    elif args.launch_campaign:
        print(f"Launching campaign {args.launch_campaign}")
        result = gophish.launch_campaign(args.launch_campaign)
        print(f"Campaign launched: {result}")
    
    elif args.get_results:
        print(f"Getting results for campaign {args.get_results}")
        results = gophish.get_results(args.get_results)
        
        with open(f'campaign_results_{args.get_results}.json', 'w') as f:
            json.dump(results, f, indent=2)
        print(f"Results saved to campaign_results_{args.get_results}.json")
    
    else:
        print("Available campaigns:")
        campaigns = gophish.get_campaigns()
        for campaign in campaigns:
            print(f"ID: {campaign['id']}, Name: {campaign['name']}, Status: {campaign['status']}")

if __name__ == '__main__':
    main()
