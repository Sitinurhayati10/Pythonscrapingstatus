import sys
sys.path.append('.')

from utils import save_to_csv

# Data baru untuk ditambahkan
new_posts = [
    {"text": "Ini adalah postingan baru yang ditambahkan melalui skrip", "emotion": "positive"},
    {"text": "Postingan kedua dengan sentimen negatif", "emotion": "negative"},
    {"text": "Postingan ketiga dengan sentimen netral", "emotion": "neutral"}
]

# Tambahkan data ke file CSV
save_to_csv(new_posts, "output/facebook_posts_cdp_cumulative.csv", mode="a")
print("Data berhasil ditambahkan!")