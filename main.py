"""Command-line interface for AutoTest-Pro X"""

import sys
from core.engine import run_full_test
from utils.report_generator import generate_report
from utils.logger import logger


def main():
    """Main CLI entry point"""
    try:
        print("\n" + "="*60)
        print("🚀 AutoTest-Pro X - CLI Version")
        print("="*60 + "\n")
        
        url = input("📍 Enter Website URL (e.g., https://example.com): ").strip()
        
        if not url:
            print("❌ URL cannot be empty")
            return
        
        print("\n⏳ Running tests... This may take a moment...\n")
        
        # Run full test
        data = run_full_test(url)
        
        # Generate report
        report_path = generate_report(data)
        
        # Display results
        print("\n" + "="*60)
        print("✅ TEST RESULTS")
        print("="*60)
        print(f"URL: {data['url']}")
        print(f"Load Time: {data['load_time']}s")
        print(f"Working Links: {data['working_links_count']}")
        print(f"Broken Links: {data['broken_links_count']}")
        print(f"Security Issues: {len(data['security_issues'])}")
        print(f"\n📄 Report saved to: {report_path}")
        print("="*60 + "\n")
    
    except KeyboardInterrupt:
        print("\n\n❌ Test interrupted by user")
        sys.exit(1)
    except Exception as e:
        logger.error(f"❌ Application error: {e}")
        print(f"\n❌ Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()