import os
import json
import csv
from typing import Optional, List, Dict, Any
from datetime import datetime
from console import Console


def read_js_script(script_name: str, script_dir: Optional[str] = None) -> str:
    """
    Helper to read a JS file from the script/ directory.
    :param script_name: Filename of the JS script (e.g., 'scroll_by.js')
    :param script_dir: Optional directory path, defaults to 'script' folder next to this file.
    :return: JS script content as string
    """
    try:
        if script_dir is None:
            script_dir = os.path.join(os.path.dirname(__file__), "script")
        script_path = os.path.join(script_dir, script_name)
        with open(script_path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"⚠️ JS script file not found: {script_path}")
        return ""
    except Exception as e:
        print(f"❌ Error reading JS script {script_name}: {e}")
        return ""


def save_to_file(
    posts: List[Dict[str, Any]],
    stats: Dict[str, Any],
    filename: str = "facebook_posts_cdp.json",
    source: str = "https://m.facebook.com/me",
    mode: str = "w"
):
    """Save posts to JSON file with statistics. Supports appending to existing file.
    
    Args:
        mode: 'w' for write (overwrite), 'a' for append
    """
    try:
        # Create output directory if filename contains output path
        if "/" in filename or "\\" in filename:
            os.makedirs(os.path.dirname(filename), exist_ok=True)
            
        # Jika mode adalah append dan file sudah ada, kita akan menambahkan data baru ke data yang sudah ada
        if mode == "a" and os.path.exists(filename):
            try:
                with open(filename, "r", encoding="utf-8") as f:
                    existing_data = json.load(f)
                
                # Gabungkan data lama dengan data baru
                existing_posts = existing_data.get("posts", [])
                combined_posts = existing_posts + posts
                
                # Perbarui statistik
                data = {
                    "scrapedAt": datetime.now().isoformat(),
                    "totalPosts": len(combined_posts),
                    "source": source,
                    "method": "CDP Session (Mobile) + Advanced Cleaning",
                    "cleaningStats": stats,
                    "posts": combined_posts,
                }
            except Exception as e:
                print(f"⚠️ Error reading existing file {filename}: {e}")
                # Jika terjadi error, gunakan data baru saja
                data = {
                    "scrapedAt": datetime.now().isoformat(),
                    "totalPosts": len(posts),
                    "source": source,
                    "method": "CDP Session (Mobile) + Advanced Cleaning",
                    "cleaningStats": stats,
                    "posts": posts,
                }
        else:
            # Mode write (default) atau file tidak ada
            data = {
                "scrapedAt": datetime.now().isoformat(),
                "totalPosts": len(posts),
                "source": source,
                "method": "CDP Session (Mobile) + Advanced Cleaning",
                "cleaningStats": stats,
                "posts": posts,
            }

        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    # print(f"💾 Clean data berhasil disimpan ke {filename}")

        # Also create CSV file for analysis
        csv_filename = filename.replace(".json", ".csv")
        save_to_csv(posts, csv_filename, mode)

        # Save cleaning report
        report_filename = filename.replace(".json", "_cleaning_report.json")
        save_cleaning_report(stats, report_filename)

    except Exception as error:
        print(f"❌ Error saving to file: {error}")


def save_cleaning_report(stats: Dict[str, Any], filename: str):
    """Save cleaning report to file. If file exists, update the content."""
    try:
        # Create output directory if filename contains output path
        if "/" in filename or "\\" in filename:
            os.makedirs(os.path.dirname(filename), exist_ok=True)

        with open(filename, "w", encoding="utf-8") as f:
            json.dump(stats, f, indent=2, ensure_ascii=False)
        print(f"📊 Cleaning report saved to {filename}")
    except Exception as error:
        print(f"❌ Error saving cleaning report: {error}")


def save_to_csv(posts: List[Dict[str, Any]], filename: str, mode: str = "w"):
    """Save posts to CSV file with sentiment analysis"""
    try:
        # Create output directory if filename contains output path
        if "/" in filename or "\\" in filename:
            os.makedirs(os.path.dirname(filename), exist_ok=True)

        # Tentukan mode write atau append
        write_mode = "w" if mode == "w" else "a"
        write_header = mode == "w" or not os.path.exists(filename)

        with open(filename, write_mode, newline="", encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile, delimiter=';')
            
            # Tulis header hanya jika file baru atau dalam mode write
            if write_header:
                writer.writerow([
                    "status_text",
                    "sentimen"
                ])

            # Hanya tulis data jika ada posts
            if posts:
                for post in posts:
                    # Pastikan kita mendapatkan teks yang benar
                    status_text = post.get("status_text", post.get("text", ""))
                    sentimen = post.get("sentimen", post.get("emotion", ""))
                    
                    # Hanya tulis baris jika status_text tidak kosong
                    if status_text and isinstance(status_text, str) and status_text.strip():
                        writer.writerow([
                            status_text.strip(),
                            sentimen
                        ])

        if mode == "a":
            Console.success(f"📊 Data CSV berhasil ditambahkan ke {filename}")
        else:
            Console.success(f"📊 Data CSV berhasil disimpan ke {filename}")
    except Exception as error:
        Console.error(f"❌ Error saat menyimpan CSV: {error}")
