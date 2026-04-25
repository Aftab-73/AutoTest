"""Report generation module - creates PDF reports"""

from typing import Dict, Any
from pathlib import Path
from datetime import datetime
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
from config import REPORT_PATH
from utils.logger import logger


class ReportGenerator:
    """Generate PDF reports from test results"""
    
    def __init__(self):
        # Ensure reports directory exists
        Path(REPORT_PATH).mkdir(exist_ok=True)
        self.styles = getSampleStyleSheet()
        self._setup_custom_styles()
    
    def _setup_custom_styles(self):
        """Setup custom paragraph styles"""
        self.styles.add(ParagraphStyle(
            name='CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1f77b4'),
            spaceAfter=30,
            alignment=1  # Center
        ))
        
        self.styles.add(ParagraphStyle(
            name='CustomHeading',
            parent=self.styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#ff7f0e'),
            spaceAfter=12,
            spaceBefore=12
        ))
    
    def _generate_filename(self, url: str) -> str:
        """Generate unique filename"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        domain = url.split("//")[-1].split("/")[0]
        return f"{REPORT_PATH}report_{domain}_{timestamp}.pdf"
    
    def _create_summary_table(self, data: Dict[str, Any]) -> Table:
        """Create summary statistics table"""
        table_data = [
            ["Metric", "Value"],
            ["URL", data['url']],
            ["Load Time", f"{data['load_time']}s"],
            ["Total Links", str(data['total_links'])],
            ["Working Links", str(data['working_links_count'])],
            ["Broken Links", str(data['broken_links_count'])],
            ["Security Issues", str(len(data['security_issues']))],
        ]
        
        table = Table(table_data, colWidths=[2.5*inch, 2.5*inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1f77b4')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ]))
        
        return table
    
    def generate_report(self, data: Dict[str, Any]) -> str:
        """Generate complete PDF report"""
        try:
            logger.info("📄 Generating PDF report...")
            
            filename = self._generate_filename(data['url'])
            doc = SimpleDocTemplate(filename)
            elements = []
            
            # Title
            elements.append(Paragraph("🚀 AutoTest-Pro X Report", self.styles['CustomTitle']))
            elements.append(Spacer(1, 0.3*inch))
            
            # Timestamp
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            elements.append(Paragraph(f"Generated: {timestamp}", self.styles['Normal']))
            elements.append(Spacer(1, 0.2*inch))
            
            # Summary Table
            elements.append(Paragraph("📊 Summary", self.styles['CustomHeading']))
            elements.append(self._create_summary_table(data))
            elements.append(Spacer(1, 0.3*inch))
            
            # Working Links Section
            elements.append(Paragraph(f"✅ Working Links ({len(data['working_links'])})", self.styles['CustomHeading']))
            if data['working_links']:
                for link in data['working_links'][:10]:  # Show first 10
                    elements.append(Paragraph(f"• {link}", self.styles['Normal']))
                if len(data['working_links']) > 10:
                    elements.append(Paragraph(f"... and {len(data['working_links']) - 10} more", self.styles['Normal']))
            else:
                elements.append(Paragraph("No working links found", self.styles['Normal']))
            elements.append(Spacer(1, 0.2*inch))
            
            # Broken Links Section
            elements.append(Paragraph(f"❌ Broken Links ({len(data['broken_links'])})", self.styles['CustomHeading']))
            if data['broken_links']:
                for link in data['broken_links'][:10]:  # Show first 10
                    elements.append(Paragraph(f"• {link}", self.styles['Normal']))
                if len(data['broken_links']) > 10:
                    elements.append(Paragraph(f"... and {len(data['broken_links']) - 10} more", self.styles['Normal']))
            else:
                elements.append(Paragraph("No broken links found! ✅", self.styles['Normal']))
            elements.append(Spacer(1, 0.2*inch))
            
            # Security Section
            elements.append(Paragraph("🔐 Security Scan Results", self.styles['CustomHeading']))
            if data['security_issues']:
                for issue in data['security_issues']:
                    elements.append(Paragraph(f"⚠️ {issue}", self.styles['Normal']))
            else:
                elements.append(Paragraph("No major security issues found! ✅", self.styles['Normal']))
            
            # Performance Section
            elements.append(Spacer(1, 0.2*inch))
            elements.append(Paragraph("⏱️ Performance", self.styles['CustomHeading']))
            perf_status = "🟢 Excellent" if data['load_time'] < 2 else "🟡 Good" if data['load_time'] < 5 else "🔴 Slow"
            elements.append(Paragraph(f"Load Time: {data['load_time']}s {perf_status}", self.styles['Normal']))
            
            # Build PDF
            doc.build(elements)
            logger.info(f"✅ Report saved: {filename}")
            return filename
        
        except Exception as e:
            logger.error(f"❌ Failed to generate report: {e}")
            raise


def generate_report(data: Dict[str, Any]) -> str:
    """Convenience function"""
    generator = ReportGenerator()
    return generator.generate_report(data)