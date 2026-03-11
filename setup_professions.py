"""
Script to create training directories for all profession categories
Run this once to set up the directory structure
"""

from pathlib import Path
from config import PROFESSION_CATEGORIES

def sanitize_profession_name(name):
    """Remove invalid Windows directory characters"""
    invalid_chars = ['<', '>', ':', '"', '/', '\\', '|', '?', '*']
    sanitized = name
    for char in invalid_chars:
        sanitized = sanitized.replace(char, '_')
    return sanitized

def setup_profession_directories():
    """Create directories for each profession category"""
    training_base = Path('data/training_images')
    training_base.mkdir(parents=True, exist_ok=True)
    
    created_count = 0
    for profession in PROFESSION_CATEGORIES:
        safe_name = sanitize_profession_name(profession)
        prof_dir = training_base / safe_name
        prof_dir.mkdir(parents=True, exist_ok=True)
        created_count += 1
    
    print(f"✓ Setup complete!")
    print(f"Created/verified directories for {len(PROFESSION_CATEGORIES)} professions")
    print(f"Total professions: {len(PROFESSION_CATEGORIES)}")
    print()
    print("Next steps:")
    print("1. Add face images to each profession folder")
    print("2. Run: python main.py train")
    print("3. Test with: python main.py image --input test.jpg")
    print()
    print("Sample professions:")
    for i, prof in enumerate(PROFESSION_CATEGORIES[:10]):
        safe_name = sanitize_profession_name(prof)
        print(f"  • {prof} (folder: {safe_name})")
    print(f"  ... and {len(PROFESSION_CATEGORIES) - 10} more")

if __name__ == '__main__':
    setup_profession_directories()
