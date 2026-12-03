"""
Rich multi-layered SVG comic panel backgrounds and story props
tailored to each of the 5 KIDSCAPE comic universes.
"""

INK = "#18243E"


def render_background(scene: str, w: int, h: int) -> str:
    """Render a full scenic background filling panel dimensions (w x h)."""
    if scene == "attic":
        return f"""
        <rect width="{w}" height="{h}" fill="#F6E9D2"/>
        <polygon points="0,0 {w},0 {w},{h*0.24} 0,{h*0.24}" fill="#E6CFA9"/>
        <!-- Bookshelf -->
        <rect x="{w*0.07}" y="{h*0.18}" width="{w*0.28}" height="{h*0.42}" rx="6" fill="#B88352" stroke="{INK}" stroke-width="2.6"/>
        <line x1="{w*0.07}" y1="{h*0.32}" x2="{w*0.35}" y2="{h*0.32}" stroke="{INK}" stroke-width="2.4"/>
        <line x1="{w*0.07}" y1="{h*0.46}" x2="{w*0.35}" y2="{h*0.46}" stroke="{INK}" stroke-width="2.4"/>
        <rect x="{w*0.1}" y="{h*0.21}" width="14" height="{h*0.11}" fill="#F27D42" stroke="{INK}" stroke-width="1.8"/>
        <rect x="{w*0.15}" y="{h*0.22}" width="14" height="{h*0.10}" fill="#5BA8E6" stroke="{INK}" stroke-width="1.8"/>
        <rect x="{w*0.20}" y="{h*0.20}" width="16" height="{h*0.12}" fill="#7B68AE" stroke="{INK}" stroke-width="1.8"/>
        <!-- Attic Window -->
        <rect x="{w*0.62}" y="{h*0.14}" width="{w*0.27}" height="{h*0.38}" rx="10" fill="#CBE7F9" stroke="{INK}" stroke-width="3"/>
        <circle cx="{w*0.79}" cy="{h*0.23}" r="14" fill="#FFF3B0"/>
        <line x1="{w*0.755}" y1="{h*0.14}" x2="{w*0.755}" y2="{h*0.52}" stroke="{INK}" stroke-width="2.5"/>
        <line x1="{w*0.62}" y1="{h*0.33}" x2="{w*0.89}" y2="{h*0.33}" stroke="{INK}" stroke-width="2.5"/>
        <!-- Floor & Wooden Chest -->
        <rect x="0" y="{h*0.72}" width="{w}" height="{h*0.28}" fill="#D6B284" stroke="{INK}" stroke-width="2.5"/>
        <rect x="{w*0.10}" y="{h*0.61}" width="{w*0.22}" height="{h*0.15}" rx="6" fill="#9E6236" stroke="{INK}" stroke-width="2.8"/>
        <rect x="{w*0.10}" y="{h*0.57}" width="{w*0.22}" height="{h*0.05}" rx="4" fill="#B57545" stroke="{INK}" stroke-width="2.8"/>
        """

    if scene in ("forest", "forest_arch", "hollow", "mushrooms"):
        arch = ""
        if scene == "forest_arch":
            arch = f'<path d="M {w*0.18} {h*0.85} Q {w*0.18} {h*0.18} {w*0.5} {h*0.18} Q {w*0.82} {h*0.18} {w*0.82} {h*0.85}" fill="none" stroke="#9AA599" stroke-width="28"/><path d="M {w*0.18} {h*0.85} Q {w*0.18} {h*0.18} {w*0.5} {h*0.18} Q {w*0.82} {h*0.18} {w*0.82} {h*0.85}" fill="none" stroke="{INK}" stroke-width="3"/>'
        glow = (
            f'<circle cx="{w*0.25}" cy="{h*0.35}" r="7" fill="#FDE68A"/><circle cx="{w*0.72}" cy="{h*0.28}" r="6" fill="#FDE68A"/><circle cx="{w*0.55}" cy="{h*0.42}" r="8" fill="#9EF0D2"/>'
            if scene in ("hollow", "mushrooms")
            else ""
        )
        mush = (
            f'<ellipse cx="{w*0.16}" cy="{h*0.72}" rx="30" ry="15" fill="#F27D42" stroke="{INK}" stroke-width="2.6"/><rect x="{w*0.14}" y="{h*0.72}" width="14" height="28" fill="#FFF3D9" stroke="{INK}" stroke-width="2.4"/>'
            if scene == "mushrooms"
            else ""
        )
        return f"""
        <rect width="{w}" height="{h}" fill="#D6EFE0"/>
        <ellipse cx="{w*0.5}" cy="{h*0.52}" rx="{w*0.42}" ry="{h*0.26}" fill="#BCE4CE" opacity="0.6"/>
        <polygon points="{w*0.36},0 {w*0.74},0 {w*0.55},{h*0.85} {w*0.18},{h*0.85}" fill="#FFF5C8" opacity="0.55"/>
        <rect x="0" y="0" width="{w*0.13}" height="{h*0.82}" fill="#7A5638" stroke="{INK}" stroke-width="2.5"/>
        <rect x="{w*0.87}" y="0" width="{w*0.13}" height="{h*0.82}" fill="#7A5638" stroke="{INK}" stroke-width="2.5"/>
        <ellipse cx="{w*0.24}" cy="{h*0.15}" rx="{w*0.28}" ry="{h*0.18}" fill="#62A87C"/>
        <ellipse cx="{w*0.76}" cy="{h*0.15}" rx="{w*0.28}" ry="{h*0.18}" fill="#4F9669"/>
        {arch}
        <path d="M 0 {h*0.72} Q {w*0.5} {h*0.64} {w} {h*0.72} L {w} {h} L 0 {h} Z" fill="#8CC47E" stroke="{INK}" stroke-width="2.5"/>
        <!-- Foreground ferns -->
        <ellipse cx="{w*0.1}" cy="{h*0.78}" rx="28" ry="14" fill="#4CA87A" stroke="{INK}" stroke-width="2"/>
        <ellipse cx="{w*0.9}" cy="{h*0.78}" rx="28" ry="14" fill="#4CA87A" stroke="{INK}" stroke-width="2"/>
        {mush}{glow}
        """

    if scene in ("brook", "mirror_lake", "bridge"):
        sky = "#293568" if scene == "mirror_lake" else "#CBE8FA"
        water = "#4B79B8" if scene == "mirror_lake" else "#6FC0EB"
        stones = (
            f'<ellipse cx="{w*0.32}" cy="{h*0.83}" rx="26" ry="11" fill="#B5B2A8" stroke="{INK}" stroke-width="2.4"/><ellipse cx="{w*0.52}" cy="{h*0.80}" rx="28" ry="12" fill="#C4C0B5" stroke="{INK}" stroke-width="2.4"/><ellipse cx="{w*0.72}" cy="{h*0.84}" rx="26" ry="11" fill="#B5B2A8" stroke="{INK}" stroke-width="2.4"/>'
            if scene == "brook"
            else ""
        )
        stars = (
            f'<circle cx="{w*0.2}" cy="{h*0.22}" r="4" fill="#FDE68A"/><circle cx="{w*0.5}" cy="{h*0.16}" r="5" fill="#FDE68A"/><circle cx="{w*0.8}" cy="{h*0.24}" r="4" fill="#FDE68A"/>'
            if scene == "mirror_lake"
            else f'<ellipse cx="{w*0.25}" cy="{h*0.25}" rx="42" ry="18" fill="#FFFFFF" opacity="0.85"/><ellipse cx="{w*0.74}" cy="{h*0.2}" rx="50" ry="20" fill="#FFFFFF" opacity="0.85"/>'
        )
        return f"""
        <rect width="{w}" height="{h}" fill="{sky}"/>
        {stars}
        <path d="M 0 {h*0.62} Q {w*0.5} {h*0.54} {w} {h*0.62} L {w} {h*0.76} L 0 {h*0.76} Z" fill="#77B977" stroke="{INK}" stroke-width="2.4"/>
        <rect x="0" y="{h*0.74}" width="{w}" height="{h*0.26}" fill="{water}" stroke="{INK}" stroke-width="2.4"/>
        {stones}
        """

    if scene in ("heart_oak", "canyon_dam", "forest_festival"):
        sky = "#252952" if scene == "forest_festival" else "#DFF2FD"
        dam = (
            f'<rect x="{w*0.30}" y="{h*0.64}" width="{w*0.40}" height="24" rx="8" fill="#8C5A34" stroke="{INK}" stroke-width="2.8"/><rect x="{w*0.36}" y="{h*0.55}" width="{w*0.28}" height="18" rx="7" fill="#A06B41" stroke="{INK}" stroke-width="2.6"/>'
            if scene == "canyon_dam"
            else ""
        )
        lanterns = (
            f'<circle cx="{w*0.24}" cy="{h*0.32}" r="11" fill="#FDE68A"/><circle cx="{w*0.74}" cy="{h*0.29}" r="11" fill="#F29F3D"/><circle cx="{w*0.5}" cy="{h*0.26}" r="12" fill="#FDE68A"/>'
            if scene == "forest_festival"
            else f'<ellipse cx="{w*0.2}" cy="{h*0.22}" rx="42" ry="16" fill="#FFFFFF" opacity="0.85"/><ellipse cx="{w*0.8}" cy="{h*0.26}" rx="44" ry="18" fill="#FFFFFF" opacity="0.85"/>'
        )
        return f"""
        <rect width="{w}" height="{h}" fill="{sky}"/>
        <path d="M {w*0.42} {h*0.76} L {w*0.45} {h*0.22} L {w*0.55} {h*0.22} L {w*0.58} {h*0.76} Z" fill="#8C5E3C" stroke="{INK}" stroke-width="3"/>
        <ellipse cx="{w*0.5}" cy="{h*0.18}" rx="{w*0.42}" ry="{h*0.20}" fill="#6AB87C" stroke="{INK}" stroke-width="2.8"/>
        <path d="M 0 {h*0.70} Q {w*0.5} {h*0.63} {w} {h*0.70} L {w} {h} L 0 {h} Z" fill="#87C97B" stroke="{INK}" stroke-width="2.5"/>
        {dam}{lanterns}
        """

    if scene in ("night_sky", "cloud_stairs", "lantern_island", "observatory"):
        stairs = (
            f'<path d="M {w*0.12} {h*0.90} Q {w*0.5} {h*0.68} {w*0.88} {h*0.48}" fill="none" stroke="#FFFFFF" stroke-width="38" stroke-linecap="round"/><path d="M {w*0.12} {h*0.90} Q {w*0.5} {h*0.68} {w*0.88} {h*0.48}" fill="none" stroke="#D8CCF5" stroke-width="30" stroke-dasharray="10 14"/>'
            if scene == "cloud_stairs"
            else ""
        )
        dome = (
            f'<path d="M {w*0.24} {h*0.74} A {w*0.26} {h*0.28} 0 0 1 {w*0.76} {h*0.74} Z" fill="#D8CCF5" stroke="{INK}" stroke-width="3"/><line x1="{w*0.5}" y1="{h*0.46}" x2="{w*0.68}" y2="{h*0.30}" stroke="#F6C95E" stroke-width="10" stroke-linecap="round"/>'
            if scene == "observatory"
            else ""
        )
        lanterns = (
            f'<circle cx="{w*0.25}" cy="{h*0.42}" r="10" fill="#FDE68A" stroke="{INK}" stroke-width="2"/><circle cx="{w*0.78}" cy="{h*0.38}" r="10" fill="#F29F3D" stroke="{INK}" stroke-width="2"/>'
            if scene == "lantern_island"
            else ""
        )
        return f"""
        <rect width="{w}" height="{h}" fill="#28235C"/>
        <path d="M 0 {h*0.42} Q {w*0.5} {h*0.24} {w} {h*0.38}" fill="none" stroke="#53499E" stroke-width="46" opacity="0.45"/>
        <circle cx="{w*0.18}" cy="{h*0.26}" r="18" fill="#FFF3B0"/>
        <circle cx="{w*0.22}" cy="{h*0.24}" r="16" fill="#28235C"/>
        <circle cx="{w*0.42}" cy="{h*0.22}" r="3.5" fill="#FDE68A"/><circle cx="{w*0.64}" cy="{h*0.18}" r="4.5" fill="#FDE68A"/><circle cx="{w*0.82}" cy="{h*0.28}" r="3.5" fill="#FFFFFF"/><circle cx="{w*0.32}" cy="{h*0.36}" r="3" fill="#FDE68A"/>
        <ellipse cx="{w*0.22}" cy="{h*0.76}" rx="95" ry="30" fill="#ECE6F9" opacity="0.92"/>
        <ellipse cx="{w*0.78}" cy="{h*0.80}" rx="105" ry="34" fill="#ECE6F9" opacity="0.92"/>
        {dome}{stairs}{lanterns}
        """

    if scene in ("workshop", "kitchen", "garden_porch"):
        bg = "#E8F5DF" if scene == "garden_porch" else "#FAF0DF"
        easel = (
            f'<rect x="{w*0.44}" y="{h*0.42}" width="64" height="52" rx="4" fill="#FFFFFF" stroke="{INK}" stroke-width="2.5"/><circle cx="{w*0.44+32}" cy="{h*0.42+26}" r="14" fill="#FBC02D"/>'
            if scene == "workshop"
            else ""
        )
        return f"""
        <rect width="{w}" height="{h}" fill="{bg}"/>
        <rect x="{w*0.56}" y="{h*0.14}" width="{w*0.32}" height="{h*0.34}" rx="10" fill="#CBE7F9" stroke="{INK}" stroke-width="3"/>
        <line x1="{w*0.72}" y1="{h*0.14}" x2="{w*0.72}" y2="{h*0.48}" stroke="{INK}" stroke-width="2.4"/>
        <rect x="0" y="{h*0.70}" width="{w}" height="{h*0.30}" fill="#D6B68B" stroke="{INK}" stroke-width="2.6"/>
        <rect x="{w*0.08}" y="{h*0.56}" width="{w*0.26}" height="{h*0.18}" rx="6" fill="#B88352" stroke="{INK}" stroke-width="2.6"/>
        <ellipse cx="{w*0.17}" cy="{h*0.49}" rx="18" ry="20" fill="#68B67A" stroke="{INK}" stroke-width="2.2"/>
        {easel}
        """

    if scene in ("palace", "river_pier", "banyan_village"):
        sky = "#FFECC9" if scene == "palace" else "#D5EEFD"
        arch = (
            f'<path d="M {w*0.10} {h*0.74} L {w*0.10} {h*0.30} Q {w*0.5} {h*0.10} {w*0.90} {h*0.30} L {w*0.90} {h*0.74}" fill="none" stroke="#C98A54" stroke-width="20"/><path d="M {w*0.10} {h*0.74} L {w*0.10} {h*0.30} Q {w*0.5} {h*0.10} {w*0.90} {h*0.30} L {w*0.90} {h*0.74}" fill="none" stroke="{INK}" stroke-width="3"/>'
            if scene == "palace"
            else ""
        )
        water = (
            f'<rect x="0" y="{h*0.66}" width="{w}" height="{h*0.34}" fill="#6AC2EB" stroke="{INK}" stroke-width="2.5"/><path d="M {w*0.22} {h*0.74} L {w*0.78} {h*0.74} L {w*0.68} {h*0.88} L {w*0.32} {h*0.88} Z" fill="#A66B3E" stroke="{INK}" stroke-width="3"/><line x1="{w*0.27}" y1="{h*0.81}" x2="{w*0.36}" y2="{h*0.81}" stroke="#F7B32B" stroke-width="5" stroke-linecap="round"/>'
            if scene == "river_pier"
            else f'<rect x="0" y="{h*0.70}" width="{w}" height="{h*0.30}" fill="#F0D7AE" stroke="{INK}" stroke-width="2.5"/>'
        )
        tree = (
            f'<ellipse cx="{w*0.5}" cy="{h*0.22}" rx="{w*0.42}" ry="{h*0.18}" fill="#62A87C" stroke="{INK}" stroke-width="2.6"/>'
            if scene == "banyan_village"
            else ""
        )
        return f"""
        <rect width="{w}" height="{h}" fill="{sky}"/>
        {tree}{arch}{water}
        """

    return f"""
    <rect width="{w}" height="{h}" fill="#E1F1FD"/>
    <circle cx="{w*0.82}" cy="{h*0.2}" r="28" fill="#FDE68A"/>
    <path d="M 0 {h*0.72} Q {w*0.5} {h*0.64} {w} {h*0.72} L {w} {h} L 0 {h} Z" fill="#8FD081" stroke="{INK}" stroke-width="2.5"/>
    """
