import json
import csv
import os
from console import Console

def convert_json_to_csv(json_file_path, csv_file_path):
    """Convert JSON data to CSV format"""
    try:
        # Read JSON data
        with open(json_file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        posts = data.get('posts', [])
        
        if not posts:
            Console.warning("No posts found in JSON file")
            return
        
        # Create output directory if needed
        os.makedirs(os.path.dirname(csv_file_path), exist_ok=True)
        
        # Write to CSV
        with open(csv_file_path, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile, delimiter=';')
            
            # Write header
            writer.writerow(['status_text', 'sentimen'])
            
            # Write data
            for post in posts:
                status_text = post.get('text', '').strip()
                sentimen = post.get('emotion', post.get('sentimen', 'neutral'))
                
                if status_text:  # Only write non-empty posts
                    writer.writerow([status_text, sentimen])
        
        Console.success(f"Successfully converted {len(posts)} posts from JSON to CSV")
        Console.success(f"Output saved to: {csv_file_path}")
        
    except Exception as e:
        Console.error(f"Error converting JSON to CSV: {e}")

if __name__ == "__main__":
    json_path = "output/facebook_posts_cdp_cumulative.json"
    csv_path = "output/facebook_posts_cdp_cumulative.csv"
    convert_json_to_csv(json_path, csv_path)