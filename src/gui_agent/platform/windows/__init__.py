from gui_agent.platform.windows.dpi import enable_dpi_awareness

# Runs on import so that no module in this package can read scaled coordinates.
enable_dpi_awareness()
