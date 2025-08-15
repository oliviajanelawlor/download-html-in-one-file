#!/usr/bin/env python3
"""
HTML File Combiner
Combines HTML, CSS, and JavaScript files into a single self-contained HTML file.
Particularly useful for Flourish visualizations and similar web projects.
"""

import os
import sys
from pathlib import Path

def combine_html_files(source_folder, output_filename="combined_visualization.html"):
    """
    Combines HTML, CSS, and JS files from a source folder into a single HTML file.
    
    Args:
        source_folder (str): Path to the folder containing the visualization files
        output_filename (str): Name of the output HTML file
    """
    
    source_path = Path(source_folder)
    
    if not source_path.exists():
        print(f"Error: Source folder '{source_folder}' does not exist.")
        return False
    
    try:
        print(f"Creating combined HTML file from '{source_folder}'...")
        
        # Read the main HTML file
        html_file = source_path / "index.html"
        if not html_file.exists():
            print(f"Error: index.html not found in '{source_folder}'")
            return False
            
        with open(html_file, 'r', encoding='utf-8') as f:
            original_html = f.read()
        print("✓ Read main HTML file")
        
        # Read CSS files
        css_content = ""
        
        # Read bundle.css if it exists
        bundle_css_file = source_path / "bundle.css"
        if bundle_css_file.exists():
            with open(bundle_css_file, 'r', encoding='utf-8') as f:
                css_content += f.read() + "\n"
            print("✓ Read bundle.css")
        
        # Read choices CSS if it exists
        choices_css_file = source_path / "choices" / "styles" / "css" / "choices.min.css"
        if choices_css_file.exists():
            with open(choices_css_file, 'r', encoding='utf-8') as f:
                css_content += f.read() + "\n"
            print("✓ Read choices.min.css")
        
        # Handle SVG icons (convert to data URIs)
        svg_replacements = {}
        svg_icons_path = source_path / "choices" / "icons"
        if svg_icons_path.exists():
            for svg_file in svg_icons_path.glob("*.svg"):
                with open(svg_file, 'r', encoding='utf-8') as f:
                    svg_content = f.read()
                # Convert to data URI
                svg_data_uri = f"data:image/svg+xml;charset=utf-8,{svg_content.replace('#', '%23')}"
                svg_replacements[f"./choices/icons/{svg_file.name}"] = svg_data_uri
                print(f"✓ Processed SVG icon: {svg_file.name}")
        
        # Apply SVG replacements to CSS
        for old_path, data_uri in svg_replacements.items():
            css_content = css_content.replace(old_path, data_uri)
        
        # Extract scripts from original HTML (preserve all script content)
        script_start = original_html.find('<script>')
        script_end = original_html.rfind('</script>') + len('</script>')
        scripts_content = original_html[script_start:script_end] if script_start != -1 else ""
        
        # Create the combined HTML
        combined_html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Combined Visualization</title>
    
    <!-- Combined CSS Styles -->
    <style>
{css_content}
    </style>
</head>
<body>
    <div class="flourish-embed flourish-chart" data-src="visualisation/15601081"></div>
    
    <!-- Combined JavaScript -->
{scripts_content}
</body>
</html>"""
        
        # Write the combined file
        with open(output_filename, 'w', encoding='utf-8') as f:
            f.write(combined_html)
        
        file_size = os.path.getsize(output_filename)
        print(f"✓ Successfully created '{output_filename}' ({file_size:,} bytes)")
        return True
        
    except Exception as e:
        print(f"Error: {str(e)}")
        return False

def main():
    """Main function to handle command line usage"""
    
    if len(sys.argv) < 2:
        print("HTML File Combiner")
        print("Usage: python3 combine_html_files.py <source_folder> [output_filename]")
        print("")
        print("Examples:")
        print("  python3 combine_html_files.py 'Untitled Visualization (4)'")
        print("  python3 combine_html_files.py my_viz_folder my_combined_viz.html")
        return
    
    source_folder = sys.argv[1]
    output_filename = sys.argv[2] if len(sys.argv) > 2 else "combined_visualization.html"
    
    success = combine_html_files(source_folder, output_filename)
    if success:
        print(f"\n🎉 Done! Your combined file is ready: {output_filename}")
    else:
        print("\n❌ Failed to create combined file.")
        sys.exit(1)

if __name__ == "__main__":
    main() 