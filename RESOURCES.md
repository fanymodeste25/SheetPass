# SheetPass Resources

## Logo and Icons

### Current Status

The project includes the following resource files:

- `logo.svg` - SVG vector logo (256x256) - newly created
- `Image` - Legacy icon file (corrupted, needs replacement)
- `ressources.qrc` - Qt resource file configuration
- `ressources_rc.py` - Compiled Qt resources

### Logo Usage

The `logo.svg` file provides a simple, scalable logo for SheetPass featuring:
- Green background (#4CAF50)
- Spreadsheet grid visualization
- SheetPass branding

### Creating Icons for Distribution

To create a proper Windows icon (.ico) from the SVG logo:

#### Using Online Tools:
1. Open https://cloudconvert.com/svg-to-ico
2. Upload `logo.svg`
3. Select output sizes: 16x16, 32x32, 48x48, 256x256
4. Download the .ico file
5. Replace the `Image` file with the generated .ico

#### Using ImageMagick (Command Line):
```bash
# Install ImageMagick first
# Convert SVG to ICO with multiple sizes
convert logo.svg -define icon:auto-resize=256,128,64,48,32,16 Image.ico
```

#### Using Inkscape:
```bash
# Export SVG to PNG first
inkscape logo.svg --export-png=logo.png --export-width=256 --export-height=256

# Then convert PNG to ICO using online tool or ImageMagick
convert logo.png -define icon:auto-resize=256,128,64,48,32,16 Image.ico
```

### Resource Compilation

After updating icons or resources:

1. Update `ressources.qrc` if needed
2. Rebuild resources:
   ```bash
   # On Windows
   ressources.bat

   # On Linux/Mac
   pyrcc5 ressources.qrc -o ressources_rc.py
   ```

### Adding New Resources

To add new images or resources:

1. Place files in the project directory
2. Edit `ressources.qrc`:
   ```xml
   <RCC>
     <qresource prefix="/">
       <file>logo.svg</file>
       <file>new_resource.png</file>
     </qresource>
   </RCC>
   ```
3. Rebuild resources using the steps above
4. Access in code: `QIcon(":/logo.svg")`

### Icon Requirements for Windows Executable

When building with PyInstaller:
- Icon file should be .ico format
- Include sizes: 16x16, 32x32, 48x48, 256x256
- Referenced in `SheetPass.spec` file
- Place in project root directory

## Updating the Application Icon

To update the application icon:

1. Create/obtain new .ico file
2. Replace `Image` file (or create `icon.ico`)
3. Update `SheetPass.spec`:
   ```python
   a = Analysis(
       ['main.py'],
       ...
       icon='icon.ico'  # Update this path
   )
   ```
4. Rebuild executable: `BUILDEXE.bat`

## Resource Best Practices

- Use SVG for scalable graphics
- Provide ICO files for Windows compatibility
- Keep resources optimized (compressed)
- Update `ressources.qrc` when adding files
- Always rebuild resources after changes
- Test icons at different sizes

## Troubleshooting

**Icon not showing in executable:**
- Verify .ico file exists
- Check SheetPass.spec configuration
- Rebuild resources and executable
- Clear PyInstaller cache: `rmdir /s build dist`

**Resource not found:**
- Ensure resources are compiled
- Check resource prefix in .qrc file
- Verify file paths in code (use `:/ prefix`)
- Rebuild with `ressources.bat`

---

For more information, see the main README.md file.
