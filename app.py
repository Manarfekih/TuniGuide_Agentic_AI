
from ui.config import configure_page, get_logo, load_css
from ui.home import render_home
from ui.session import initialize_session
from ui.sidebar import render_sidebar
from ui.chat import render_chat


configure_page()
load_css()
initialize_session()

logo = get_logo()
render_sidebar(logo)
render_home(logo)
render_chat()
