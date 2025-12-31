"""
PyOS Web Browser - Full-featured browser with HTML rendering engine
"""
import re
import urllib.parse
import html.parser
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
import json

@dataclass
class HTMLNode:
    tag: str
    attributes: Dict[str, str]
    children: List['HTMLNode']
    text: str
    parent: Optional['HTMLNode'] = None
    
    def __init__(self, tag: str = "", attributes: Dict = None, text: str = ""):
        self.tag = tag
        self.attributes = attributes or {}
        self.children = []
        self.text = text
        self.parent = None

class HTMLParser(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.root = HTMLNode(tag="html")
        self.current = self.root
        self.stack = [self.root]
    
    def handle_starttag(self, tag, attrs):
        node = HTMLNode(tag=tag, attributes=dict(attrs))
        node.parent = self.current
        self.current.children.append(node)
        self.current = node
        self.stack.append(node)
    
    def handle_endtag(self, tag):
        while self.stack and self.stack[-1].tag != tag:
            self.stack.pop()
        if self.stack:
            self.stack.pop()
        if self.stack:
            self.current = self.stack[-1]
    
    def handle_data(self, data):
        if data.strip():
            text_node = HTMLNode(tag="text", text=data.strip())
            text_node.parent = self.current
            self.current.children.append(text_node)

class BrowserEngine:
    def __init__(self):
        self.current_url = ""
        self.history: List[str] = []
        self.history_index = -1
        self.bookmarks: List[Dict[str, str]] = []
        self.cache: Dict[str, HTMLNode] = {}
        self.cookies: Dict[str, Dict[str, str]] = {}
        self.dom: Optional[HTMLNode] = None
        self.css_styles: Dict[str, Dict] = {}
        self.rendered_content: List[str] = []
        self.page_title = ""
    
    def navigate(self, url: str) -> bool:
        """Navigate to a URL"""
        # Handle relative URLs
        if not url.startswith(("http://", "https://", "file://")):
            if url.startswith("//"):
                url = "http:" + url
            elif url.startswith("/"):
                url = "http://localhost" + url
            else:
                if self.current_url:
                    base = "/".join(self.current_url.split("/")[:-1])
                    url = base + "/" + url
                else:
                    url = "http://" + url
        
        # Parse URL
        parsed = urllib.parse.urlparse(url)
        
        # Handle different URL schemes
        if parsed.scheme == "file":
            content = self._load_file(parsed.path)
        elif parsed.scheme in ("http", "https"):
            content = self._fetch_http(url)
        else:
            # Try to load as local file
            content = self._load_file(url)
        
        if content:
            self.current_url = url
            if url not in self.history:
                self.history.append(url)
                self.history_index = len(self.history) - 1
            else:
                self.history_index = self.history.index(url)
            self._parse_html(content)
            return True
        return False
    
    def _load_file(self, path: str) -> Optional[str]:
        """Load local file"""
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return f.read()
        except:
            return None
    
    def _fetch_http(self, url: str) -> Optional[str]:
        """Fetch HTTP content (simplified - in real browser would use requests/urllib)"""
        # For demonstration, return mock HTML
        if "google" in url.lower():
            return """
<!DOCTYPE html>
<html>
<head><title>Google</title></head>
<body>
<h1>Welcome to Google</h1>
<p>Search the web</p>
<form><input type="text" name="q"><button>Search</button></form>
</body>
</html>
"""
        elif "example" in url.lower():
            return """
<!DOCTYPE html>
<html>
<head><title>Example Domain</title></head>
<body>
<h1>Example Domain</h1>
<p>This domain is for use in illustrative examples.</p>
</body>
</html>
"""
        else:
            return f"""
<!DOCTYPE html>
<html>
<head><title>PyOS Browser</title></head>
<body>
<h1>Welcome to PyOS Browser</h1>
<p>You are viewing: {url}</p>
<p>This is a demonstration browser built into PyOS.</p>
</body>
</html>
"""
    
    def _parse_html(self, html_content: str):
        """Parse HTML content into DOM"""
        parser = HTMLParser()
        parser.feed(html_content)
        self.dom = parser.root
        
        # Extract title
        self._extract_title()
        
        # Render content
        self._render()
    
    def _extract_title(self):
        """Extract page title from DOM"""
        def find_title(node):
            if node.tag == "title":
                return node.children[0].text if node.children else ""
            for child in node.children:
                result = find_title(child)
                if result:
                    return result
            return ""
        
        self.page_title = find_title(self.dom) if self.dom else "Untitled"
    
    def _render(self):
        """Render DOM to text representation"""
        self.rendered_content = []
        if self.dom:
            self._render_node(self.dom, 0)
    
    def _render_node(self, node: HTMLNode, indent: int = 0):
        """Recursively render HTML node"""
        prefix = "  " * indent
        
        if node.tag == "text":
            if node.text.strip():
                self.rendered_content.append(prefix + node.text)
        elif node.tag in ("html", "body", "div", "span"):
            for child in node.children:
                self._render_node(child, indent)
        elif node.tag == "h1":
            self.rendered_content.append(prefix + "# " + self._get_text_content(node))
        elif node.tag == "h2":
            self.rendered_content.append(prefix + "## " + self._get_text_content(node))
        elif node.tag == "h3":
            self.rendered_content.append(prefix + "### " + self._get_text_content(node))
        elif node.tag == "p":
            text = self._get_text_content(node)
            if text:
                self.rendered_content.append(prefix + text)
        elif node.tag == "a":
            text = self._get_text_content(node)
            href = node.attributes.get("href", "")
            self.rendered_content.append(prefix + f"[{text}]({href})")
        elif node.tag == "ul":
            for child in node.children:
                self._render_node(child, indent)
        elif node.tag == "li":
            text = self._get_text_content(node)
            self.rendered_content.append(prefix + "• " + text)
        elif node.tag in ("br", "hr"):
            self.rendered_content.append("")
        elif node.tag == "form":
            self.rendered_content.append(prefix + "[Form]")
            for child in node.children:
                self._render_node(child, indent + 1)
        elif node.tag == "input":
            input_type = node.attributes.get("type", "text")
            name = node.attributes.get("name", "")
            placeholder = node.attributes.get("placeholder", "")
            self.rendered_content.append(prefix + f"[{input_type} input: {name}]")
        elif node.tag == "button":
            text = self._get_text_content(node)
            self.rendered_content.append(prefix + f"[Button: {text}]")
        else:
            # Render other tags
            for child in node.children:
                self._render_node(child, indent)
    
    def _get_text_content(self, node: HTMLNode) -> str:
        """Extract text content from node and children"""
        text_parts = []
        if node.text:
            text_parts.append(node.text)
        for child in node.children:
            if child.tag == "text":
                text_parts.append(child.text)
            else:
                text_parts.append(self._get_text_content(child))
        return " ".join(text_parts).strip()
    
    def back(self) -> bool:
        """Navigate back"""
        if self.history_index > 0:
            self.history_index -= 1
            return self.navigate(self.history[self.history_index])
        return False
    
    def forward(self) -> bool:
        """Navigate forward"""
        if self.history_index < len(self.history) - 1:
            self.history_index += 1
            return self.navigate(self.history[self.history_index])
        return False
    
    def reload(self) -> bool:
        """Reload current page"""
        if self.current_url:
            # Remove from cache
            if self.current_url in self.cache:
                del self.cache[self.current_url]
            return self.navigate(self.current_url)
        return False
    
    def add_bookmark(self, title: str, url: str):
        """Add bookmark"""
        self.bookmarks.append({"title": title, "url": url})
    
    def get_rendered_content(self) -> List[str]:
        """Get rendered page content"""
        return self.rendered_content
    
    def get_title(self) -> str:
        """Get current page title"""
        return self.page_title
    
    def get_url(self) -> str:
        """Get current URL"""
        return self.current_url

class Browser:
    def __init__(self, width: int = 80, height: int = 24):
        self.engine = BrowserEngine()
        self.width = width
        self.height = height
        self.address_bar = ""
        self.status_bar = "Ready"
        self.scroll_position = 0
        self.search_engine = "https://www.google.com/search?q="
    
    def start(self):
        """Start browser session"""
        # Navigate to default page
        default_url = "about:home"
        if default_url == "about:home":
            self._show_home_page()
        else:
            self.engine.navigate(default_url)
    
    def _show_home_page(self):
        """Show browser home page"""
        self.engine.dom = HTMLNode(tag="html")
        body = HTMLNode(tag="body")
        self.engine.dom.children.append(body)
        
        title_node = HTMLNode(tag="h1", text="PyOS Browser")
        body.children.append(title_node)
        
        welcome = HTMLNode(tag="p", text="Welcome to PyOS Web Browser")
        body.children.append(welcome)
        
        instructions = HTMLNode(tag="p", text="Enter a URL in the address bar to begin browsing")
        body.children.append(instructions)
        
        self.engine.page_title = "PyOS Browser Home"
        self.engine._render()
    
    def navigate_to(self, url: str):
        """Navigate to URL"""
        self.status_bar = "Loading..."
        success = self.engine.navigate(url)
        if success:
            self.status_bar = f"Loaded: {self.engine.get_title()}"
            self.scroll_position = 0
        else:
            self.status_bar = "Error: Could not load page"
    
    def search(self, query: str):
        """Search the web"""
        search_url = self.search_engine + urllib.parse.quote(query)
        self.navigate_to(search_url)
    
    def render_display(self) -> List[str]:
        """Render browser display"""
        lines = []
        
        # Address bar
        lines.append("─" * self.width)
        lines.append(f"URL: {self.address_bar:<{self.width-5}}")
        lines.append("─" * self.width)
        
        # Content area
        content = self.engine.get_rendered_content()
        visible_lines = content[self.scroll_position:self.scroll_position + self.height - 5]
        
        for line in visible_lines:
            # Word wrap long lines
            if len(line) > self.width - 2:
                words = line.split()
                current_line = ""
                for word in words:
                    if len(current_line + word) < self.width - 2:
                        current_line += word + " "
                    else:
                        if current_line:
                            lines.append(" " + current_line.strip())
                        current_line = word + " "
                if current_line:
                    lines.append(" " + current_line.strip())
            else:
                lines.append(" " + line)
        
        # Status bar
        lines.append("─" * self.width)
        lines.append(f"{self.status_bar:<{self.width}}")
        lines.append("─" * self.width)
        
        return lines[:self.height]
    
    def handle_input(self, command: str):
        """Handle user input"""
        if command.startswith("http://") or command.startswith("https://"):
            self.address_bar = command
            self.navigate_to(command)
        elif command.startswith("go "):
            url = command[3:].strip()
            self.address_bar = url
            self.navigate_to(url)
        elif command.startswith("search "):
            query = command[7:].strip()
            self.search(query)
        elif command == "back":
            self.engine.back()
            self.status_bar = f"Back: {self.engine.get_url()}"
        elif command == "forward":
            self.engine.forward()
            self.status_bar = f"Forward: {self.engine.get_url()}"
        elif command == "reload" or command == "refresh":
            self.engine.reload()
            self.status_bar = "Page reloaded"
        elif command == "home":
            self._show_home_page()
            self.status_bar = "Home"
        else:
            # Treat as URL
            self.address_bar = command
            self.navigate_to(command)
    
    def scroll_up(self, lines: int = 3):
        """Scroll up"""
        self.scroll_position = max(0, self.scroll_position - lines)
    
    def scroll_down(self, lines: int = 3):
        """Scroll down"""
        max_scroll = len(self.engine.get_rendered_content()) - self.height + 5
        self.scroll_position = min(max_scroll, self.scroll_position + lines)

