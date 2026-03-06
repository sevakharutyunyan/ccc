from crewai_tools import (
    DirectoryReadTool,
    DirectorySearchTool,
    FileReadTool,
    FileWriterTool,
    TavilySearchTool,
)

from ccc.tools.bash import bash

dir_read = DirectoryReadTool()
file_read = FileReadTool()
file_write = FileWriterTool()
search_files = DirectorySearchTool()
web_search = TavilySearchTool()

ALL_TOOLS = [bash, dir_read, file_read, file_write, search_files, web_search]
