# SheetPass

A lightweight, cross-platform spreadsheet manager built with PyQt5 and Python.

## Overview

SheetPass is a desktop application designed for managing and editing spreadsheet data with a user-friendly interface. It provides essential spreadsheet functionality including data entry, file import/export, and data manipulation tools.

## Features

- **Spreadsheet Editor**: Full-featured table widget with editable cells
- **File Management**:
  - Create new spreadsheets
  - Open existing files (JSON, CSV)
  - Save and export to multiple formats
  - Auto-save functionality
- **Data Operations**:
  - Add/delete rows and columns
  - Search and filter data
  - Clear cells or entire sheets
  - Copy and paste functionality
- **User Interface**:
  - Intuitive menu bar and toolbar
  - Status bar with cell information
  - Keyboard shortcuts for common operations
  - Modern, clean design
- **Import/Export**:
  - CSV file import and export
  - JSON format for project files
  - Preserve formatting and structure

## Requirements

- Python 3.6 or higher
- PyQt5 >= 5.12.3
- PyInstaller >= 4.0 (for building executables)

## Installation

### From Source

1. Clone the repository:
```bash
git clone https://github.com/yourusername/SheetPass.git
cd SheetPass
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python main.py
```

### Building Executable (Windows)

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Build resources:
```bash
ressources.bat
```

3. Build executable:
```bash
BUILDEXE.bat
```

The executable will be created in the `dist` folder.

### Creating Installer (Windows)

After building the executable, you can create an installer using Inno Setup:

1. Install [Inno Setup](https://jrsoftware.org/isinfo.php)
2. Open `setup.iss` in Inno Setup Compiler
3. Click "Build" to create the installer

## Usage

### Basic Operations

**Creating a New Spreadsheet:**
- File → New (Ctrl+N)

**Opening a File:**
- File → Open (Ctrl+O)
- Select JSON or CSV file

**Saving:**
- File → Save (Ctrl+S) - Save current file
- File → Save As (Ctrl+Shift+S) - Save with new name

**Importing CSV:**
- File → Import CSV
- Select your CSV file

**Exporting to CSV:**
- File → Export to CSV
- Choose destination and filename

### Keyboard Shortcuts

- `Ctrl+N` - New file
- `Ctrl+O` - Open file
- `Ctrl+S` - Save file
- `Ctrl+Shift+S` - Save As
- `Ctrl+Q` - Quit application
- `Delete` - Clear selected cells
- `Double-click` - Edit cell
- `Enter` - Confirm cell edit

### Working with Data

**Adding Rows/Columns:**
- Use toolbar buttons "Add Row" or "Add Column"
- New rows/columns are added at the end

**Deleting Rows/Columns:**
1. Select a cell in the row/column to delete
2. Click "Delete Row" or "Delete Column" button
3. Confirm the deletion

**Searching Data:**
- Use the search box at the top
- Type your search term
- Rows without matches will be hidden

**Clearing Data:**
- Select cells and press Delete to clear selection
- Edit → Clear All to clear entire sheet

## File Formats

### JSON Format
SheetPass uses JSON as its native format, storing:
- Cell data and values
- Row and column counts
- Column headers
- Metadata

Example structure:
```json
{
  "rows": 50,
  "cols": 26,
  "headers": ["A", "B", "C", ...],
  "cells": {
    "0,0": "Value",
    "0,1": "Another Value"
  }
}
```

### CSV Format
- Standard CSV format
- UTF-8 encoding
- Comma-separated values
- Empty rows are skipped on export

## Project Structure

```
SheetPass/
├── main.py                 # Application entry point
├── fichier/                # Core modules
│   ├── __init__.py        # Package initialization
│   └── fusion.py          # Main UI component (fusionSheet class)
├── ressources_rc.py       # Qt resources (auto-generated)
├── ressources.qrc         # Qt resource definitions
├── SheetPass.spec         # PyInstaller configuration
├── setup.iss              # Inno Setup installer config
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Logging

SheetPass creates a log file (`sheetpass.log`) in the application directory. This file contains:
- Application startup/shutdown events
- File operations (open, save, import, export)
- Errors and warnings
- User actions (row/column operations)

Check this file if you encounter any issues.

## Troubleshooting

### Application won't start
- Ensure Python 3.6+ is installed
- Install dependencies: `pip install -r requirements.txt`
- Check `sheetpass.log` for error messages

### File won't open
- Verify the file format (JSON or CSV)
- Check file permissions
- Ensure the file is not corrupted

### Data not saving
- Check write permissions in the target directory
- Ensure sufficient disk space
- Verify the file path is valid

### Import CSV issues
- Ensure the CSV file uses UTF-8 encoding
- Check for proper CSV formatting (comma-separated)
- Verify the file is not open in another application

## Development

### Setting Up Development Environment

1. Fork and clone the repository
2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Make your changes
5. Test thoroughly
6. Submit a pull request

### Code Structure

- `main.py`: Application initialization and entry point
- `fichier/fusion.py`: Main UI widget (fusionSheet class)
  - Handles all spreadsheet operations
  - Manages file I/O
  - Implements UI components

### Adding Features

To add new features:
1. Modify `fichier/fusion.py` for UI changes
2. Add menu items and actions in `create_menu_bar()`
3. Implement handlers and connect signals
4. Update documentation

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source. Please check the repository for license information.

## Support

For issues, questions, or contributions:
- Open an issue on GitHub
- Check the `sheetpass.log` file for errors
- Review the documentation

## Version History

### Version 1.0.0 (Current)
- Initial release
- Basic spreadsheet functionality
- CSV import/export
- JSON file format support
- Search and filter
- Row/column operations

## Credits

Built with:
- [Python](https://www.python.org/)
- [PyQt5](https://www.riverbankcomputing.com/software/pyqt/)
- [PyInstaller](https://www.pyinstaller.org/)

---

**SheetPass** - Simple, efficient spreadsheet management.
