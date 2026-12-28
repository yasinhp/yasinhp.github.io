"""Generate the static pages of yasinhp.github.io (shared nav/footer, one file per tab/subtab)."""
import os, json, sys
sys.path.insert(0, os.path.dirname(__file__))
from robots import voxl, microquad, jackal, jackal_group, CONE

OUT = os.path.expanduser("~/yasinhp.github.io")
SCHOLAR = "https://scholar.google.com/citations?user=sS-b1pMAAAAJ"
LINKEDIN = "https://www.linkedin.com/in/yasin-hasanpoor-366a53179"
SITE = "https://yasinhp.github.io/"
GITHUB = "https://github.com/yasinhp"
PAGES = []
EMAIL = "yhasanpo@stevens.edu"
ASSET_V = "29"  # bump after changing style.css / main.js / drone3d.js
ADDRESS = "Safe Autonomous Systems Lab, Department of Mechanical Engineering<br>Stevens Institute of Technology, Hoboken, NJ 07030, US"

ACADEMIC = [("sas-lab.html", "SAS Lab: aerial &amp; ground robots"), ("asr-lab.html", "ASR Lab: wearable AI"), ("teaching.html", "Teaching")]
INDUSTRY = [("innodiba.html", "Innodiba GmbH"), ("solar-robot.html", "Solar-panel cleaning robot"), ("bioprinter.html", "3D bio-printer controller")]


def nav(active):
    def item(href, label, key):
        return '<a class="tab%s" href="%s">%s</a>' % (" on" if active == key else "", href, label)

    def group(label, key, subs):
        links = "".join('<a href="%s">%s</a>' % s for s in subs)
        return ('<div class="drop"><a class="tab%s" href="%s">%s <span class="caret">&#9662;</span></a>'
                '<div class="menu">%s</div></div>') % (" on" if active == key else "", subs[0][0], label, links)

    return ('<nav class="top"><div class="wrap">'
            '<a class="brand" href="index.html">Yasin Hasanpoor</a><div class="tabs">'
            + item("index.html", "About", "about")
            + item("education.html", "Education", "education")
            + item("publications.html", "Publications", "publications")
            + group("Academic Background", "academic", ACADEMIC)
            + group("Industry Background", "industry", INDUSTRY)
            + item("contact.html", "Contact", "contact")
            + '</div></div></nav>')


def subtabs(subs, current):
    return ('<div class="subtabs"><div class="wrap">'
            + "".join('<a class="%s" href="%s">%s</a>' % ("on" if h == current else "", h, l) for h, l in subs)
            + '</div></div>')


def page(fname, title, active, body, sub=None, desc=None):
    desc = desc or ("Yasin Hasanpoor: Ph.D. student in Mechanical Engineering at Stevens Institute of Technology. "
                    "Safe learning-based autonomy for aerial and ground robots.")
    url = SITE if fname == "index.html" else SITE + fname
    full_title = ("Yasin Hasanpoor | Ph.D. Student, Safe Autonomous Robots | Stevens Institute of Technology"
                  if fname == "index.html" else f"{title} | Yasin Hasanpoor")
    PAGES.append(url)
    ld = ('<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "Person", "name": "Yasin Hasanpoor", "url": SITE,
        "image": SITE + "img/yasin-suit.webp", "jobTitle": "Ph.D. Student, Mechanical Engineering",
        "affiliation": {"@type": "CollegeOrUniversity", "name": "Stevens Institute of Technology"},
        "alumniOf": [{"@type": "CollegeOrUniversity", "name": "University of Tehran"},
                     {"@type": "CollegeOrUniversity", "name": "Iran University of Science and Technology"}],
        "knowsAbout": ["Safe reinforcement learning", "Autonomous aerial robots", "Control barrier functions",
                       "Robot perception", "Sim-to-real transfer"],
        "sameAs": [SCHOLAR, LINKEDIN, GITHUB]}) + '</script>')
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{full_title}</title>
  <meta name="description" content="{desc}">
  <meta name="author" content="Yasin Hasanpoor">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="{'profile' if fname == 'index.html' else 'website'}">
  <meta property="og:title" content="{full_title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}img/yasin-suit.webp">
  <meta name="twitter:card" content="summary">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Crect width='100' height='100' rx='20' fill='%230d47a1'/%3E%3Ctext x='50' y='68' font-size='52' text-anchor='middle' fill='white' font-family='Georgia'%3EYH%3C/text%3E%3C/svg%3E">
  {ld if fname == 'index.html' else ''}
  <link rel="stylesheet" href="style.css?v={ASSET_V}">
</head>
<body>
{nav(active)}
{subtabs(*sub) if sub else ""}
<main>
{body}
</main>
<footer><div class="wrap"><span>&copy; 2026 Yasin Hasanpoor</span>
  <span><a href="mailto:{EMAIL}">Email</a> &middot; <a href="{SCHOLAR}">Google Scholar</a> &middot; <a href="{LINKEDIN}">LinkedIn</a> &middot; <a href="{GITHUB}">GitHub</a> &middot; <a href="files/Yasin_Hasanpoor_CV.pdf">CV (PDF)</a></span></div></footer>
<script src="main.js?v={ASSET_V}" defer></script>
<script src="drone3d.js?v={ASSET_V}" defer></script>
<script src="fleet3d.js?v={ASSET_V}" defer></script>
</body>
</html>
'''
    with open(os.path.join(OUT, fname), "w") as f:
        f.write(html)
    print("wrote", fname)


def chips(items):
    return '<ul class="chips">' + "".join("<li>%s</li>" % i for i in items) + "</ul>"


def steps(items):
    return '<ol class="steps">' + "".join("<li><strong>%s:</strong> %s</li>" % i for i in items) + "</ol>"


def hero(color, title, kicker, art="", extra=""):
    return f'''<header class="band {color} pagehero"><div class="wrap herogrid">
  <div><h1>{title}</h1><p class="kicker">{kicker}</p>{extra}</div>
  <div class="heroart" aria-hidden="true">{art}</div>
</div></header>'''


ME = '<span class="me">Y. Hasanpoor</span>'
PUB_NOTE = f'<p class="note-s">A selection; see all papers with abstracts on the <a href="publications.html">Publications</a> page, or on <a href="{SCHOLAR}">Google Scholar</a>.</p>'

# ------------------------------------------------------------------ About
about = f'''
<header class="band blue home"><div class="wrap herogrid">
  <div>
    <h1>Yasin Hasanpoor</h1>
    <p class="role">Ph.D. Student, Mechanical Engineering</p>
    <p class="loc">{ADDRESS}</p>
    <div class="links">
      <a class="btn solid" href="#about">About</a>
      <a class="btn" href="education.html">Education</a>
      <a class="btn" href="publications.html">Publications</a>
      <a class="btn" href="sas-lab.html">Academic Background</a>
      <a class="btn" href="innodiba.html">Industry Background</a>
      <a class="btn" href="contact.html">Contact</a>
    </div>
  </div>
  <div class="fleet" aria-hidden="true">
    <div class="fl-voxl" id="voxl-slot"></div>
    <div class="fl-jackal">{jackal()}</div>
    <div class="fl-human"><svg viewBox="0 0 140 160">
      <defs><radialGradient id="shieldg" cx="50%" cy="100%" r="100%"><stop offset="0" stop-color="#8fe8ff" stop-opacity="0.05"/><stop offset="0.75" stop-color="#8fe8ff" stop-opacity="0.22"/><stop offset="1" stop-color="#d4f6ff" stop-opacity="0.7"/></radialGradient></defs>
      <ellipse class="zone" cx="70" cy="150" rx="66" ry="9"/>
      <g class="person"><circle cx="70" cy="58" r="11"/><path d="M56,76 q14,-8 28,0 l4,36 h-8 l-2,34 h-8 l-2,-30 l-2,30 h-8 l-2,-34 h-8z"/></g>
      <path class="dome" d="M4,150 C4,40 136,40 136,150 A66,9 0 0 1 4,150z"/>
      <text class="tag" x="70" y="22" text-anchor="middle">safety shield</text>
    </svg></div>
  </div>
</div></header>

<section class="band white" id="about"><div class="wrap aboutgrid reveal">
  <figure class="portrait suit-about"><img src="img/yasin-suit.webp" alt="Yasin Hasanpoor" width="520" height="488"></figure>
  <div>
  <h2>About</h2>
  <p class="lead">I help robots make their own decisions and stay safe while doing it. My work combines
    reinforcement learning with model-based safety: a learned policy decides what to do, and a checkable safety layer
    keeps its commands safe even when the policy or the perception is wrong.</p>
  <p>My background runs from mechanical engineering and control, through a master's in mechatronics engineering, to
    research on aerial and ground robots, embedded AI for wearable health devices, and five years of leading industrial
    automation projects.</p>
  </div>
</div></section>


<section class="band white"><div class="wrap reveal">
  <h2>Skills</h2>
  <div class="skillgrid">
    <div class="skill"><h3>Reinforcement learning</h3><p>PPO, SAC; safe and robust RL, reward and curriculum design, sim-to-real transfer, Stable-Baselines3, Gymnasium</p></div>
    <div class="skill"><h3>Safety &amp; control</h3><p>Control barrier functions (CBF, HOCBF), QP-based safety filters, shielding, MPC, LQR, PID, trajectory tracking</p></div>
    <div class="skill"><h3>Planning &amp; perception</h3><p>Motion primitives, collision-probability planning, world-frame mapping, monocular metric depth (Depth Anything V2), depth calibration, sensor fusion (camera, IMU, LiDAR), OpenCV</p></div>
    <div class="skill"><h3>Robots &amp; hardware</h3><p>ModalAI VOXL quadrotors, PX4, MAVROS/MAVLink, Clearpath Jackal, DJI Tello; ARM Cortex, ESP32 microcontrollers; sensors, drives, actuators</p></div>
    <div class="skill"><h3>Robotics software</h3><p>ROS/ROS2, Gazebo, MuJoCo, PyBullet (gym-pybullet-drones), Isaac Sim, MATLAB/Simulink</p></div>
    <div class="skill"><h3>Machine learning</h3><p>PyTorch, TensorFlow; CNNs, CNN-MLP, transfer learning, multimodal fusion, model compression, on-device inference</p></div>
    <div class="skill"><h3>Signal processing</h3><p>PPG, GSR, IMU biosignals; continuous wavelet transform, filtering, Kalman filtering</p></div>
    <div class="skill"><h3>Industrial automation</h3><p>PLCs (Siemens, ABB, Schneider Electric), SEW drives and gear motors, Honeywell instrumentation, servo commissioning, process-line design</p></div>
    <div class="skill"><h3>Design &amp; programming</h3><p>SolidWorks, mechanical and mechatronic design, prototyping; Python, C/C++, MATLAB, Bash, Git, Linux, LaTeX</p></div>
  </div>
</div></section>

<section class="band white projects" id="projects"><div class="proj-track"><div class="proj-stage">
 <div class="wrap projgrid">
  <div class="proj-text">
    <h2>Current projects</h2>
    <div class="proj-slides">
      <article class="proj-slide is-on" data-i="0">
        <span class="pk">01 &middot; Safety</span>
        <h3>Safe vision-based navigation for autonomous vehicles</h3>
        <p>How can a robot that sees the world through a single camera reach its goal without hitting anything? A learned
          policy chooses the motion, and a safety layer &mdash; a short obstacle memory, a motion-primitive planner and a
          control-barrier filter &mdash; checks every command before it reaches the motors. A small quadrotor flies
          to a goal through unknown, cluttered rooms; in simulation it reaches the goal in 72.0% of cluttered flights,
          against 28.3% for a policy trained on raw images.</p>
        <p class="pmeta"><span class="pbadge acc">Accepted</span> IEEE SoutheastCon 2027 &middot; <a href="publications.html#y2027">Paper</a> &middot; <a href="sas-lab.html">Full pipeline</a></p>
      </article>
      <article class="proj-slide" data-i="1">
        <span class="pk">02 &middot; Perception</span>
        <h3>Reliable perception from a single camera</h3>
        <p>A small robot often carries only one camera, so it must estimate how far away things are from a single image.
          This project studies how far a robot can trust that estimate, and how perception and safe motion should work
          together when the view is limited.</p>
        <p class="pmeta"><span class="pbadge rev">In progress</span> Details will be added after publication.</p>
      </article>
    </div>
    <div class="proj-dots" role="tablist"><button type="button" data-i="0" class="is-on"><i></i>Safety</button><button type="button" data-i="1"><i></i>Perception</button></div>
  </div>
  <div class="proj-media">
    <figure class="proj-vis is-on" data-i="0">
      <img class="pv-room" src="img/proj_room.webp" alt="Rendered test room modelled on the lab flight area: carpet floor, safety-net walls and varied obstacles" loading="lazy" width="1200" height="900">
      <div class="pv-shield" aria-hidden="true"></div>
      <div class="drone3d" data-mode="show" aria-hidden="true"></div>
      <img class="pv-cam" src="img/proj_cam.webp" alt="The drone's onboard camera view" loading="lazy" width="800" height="600">
      <figcaption>Test room modelled on the lab flight area &middot; inset: the drone's onboard camera</figcaption>
    </figure>
    <figure class="proj-vis" data-i="1">
      <img src="img/proj_depth.webp" alt="Simulated onboard camera image next to the depth estimated from it" loading="lazy" width="1470" height="600">
      <figcaption>Simulation: the onboard camera image, and the depth estimated from that single image</figcaption>
    </figure>
  </div>
 </div>
</div></div></section>

<section class="band light"><div class="wrap reveal">
  <h2>Explore</h2>
  <div class="landing" id="landing-pad" aria-hidden="true"><span>H</span></div>
  <div class="tiles">
    <a class="tile blue" href="sas-lab.html"><span class="tile-art">{voxl()}</span><strong>Aerial &amp; ground robots</strong><span>Safe Autonomous Systems Lab</span></a>
    <a class="tile red" href="asr-lab.html"><span class="tile-art"><svg viewBox="0 0 120 120"><rect x="38" y="4" width="44" height="112" rx="16" fill="#333"/><rect x="20" y="34" width="80" height="54" rx="14" fill="#111"/><path class="wave" d="M26,62 h10 l4,-14 l5,22 l4,-8 h8 l4,-14 l5,22 l4,-8 h8 l4,-14 l5,22 l4,-8 h10 l4,-14 l5,22 l4,-8 h10" fill="none" stroke="#ff5c5c" stroke-width="2.5"/></svg></span><strong>Wearable AI</strong><span>Assistive and Social Robotics Lab</span></a>
    <a class="tile slate" href="innodiba.html"><span class="tile-art"><svg viewBox="0 0 120 120"><g class="spin"><circle cx="60" cy="60" r="34" fill="none" stroke="#b0bec5" stroke-width="14" stroke-dasharray="12 8"/><circle cx="60" cy="60" r="22" fill="#b0bec5"/><circle cx="60" cy="60" r="9" fill="#1d2736"/></g></svg></span><strong>Industry</strong><span>Automation, robots and machines</span></a>
  </div>
</div></section>
'''
page("index.html", "About", "about", about + '<div class="drone3d" data-mode="page" aria-hidden="true"></div>')

# ------------------------------------------------------------------ Education
def degree(when, title, rows):
    rws = "".join('<div class="erow"><span class="ek">%s</span><span class="ev">%s</span></div>' % r for r in rows)
    return '<div class="edeg"><span class="when">%s</span><h3>%s</h3>%s</div>' % (when, title, rws)

def school(key, logo, name, place, photo_alt, degrees, flip=False, credit=""):
    return ('<article class="school-block reveal%s" id="%s"><div class="school-head">'
            '<div class="elogo"><img src="img/logos/%s" alt="%s logo" loading="lazy"></div>'
            '<div><h2>%s</h2><p class="school">%s</p></div></div>'
            '<div class="school-body">%s</div>'
            '<figure class="campus"><img src="img/campus/%s.webp" alt="%s" loading="lazy"></figure>%s</article>') % (
        " flip" if flip else "", key, logo, name, name, place, "".join(degrees), key, photo_alt,
        ('<p class="credit">%s</p>' % credit) if credit else "")

schools = [
    school("stevens", "stevens.png", "Stevens Institute of Technology", "Hoboken, NJ, US", "Edwin A. Stevens Hall, Stevens Institute of Technology, Hoboken",
           [degree("Jan. 2025 &ndash; Dec. 2028 (expected)", "Ph.D. in Mechanical Engineering",
                   [("Lab", "Safe Autonomous Systems (SAS) Lab: safe reinforcement learning, safety filters, vision-based navigation"),
                    ("Award", "Provost Fellowship, $75,000 (Jan. 2025 &ndash; Jan. 2026)"),
                    ("Coursework", "Autonomous Mobile Robots, Modern Control Engineering, Introduction to Robotics, Applied Machine Learning")]),
            degree("Jan. 2025 &ndash; May 2026", "Graduate Certificate in Robotics and Control", [])],
           credit='Photo: Jeffrey Vock Photography, <a href="https://commons.wikimedia.org/wiki/File:EAS_Hall_SIT.jpg">Wikimedia Commons</a>, '
                  '<a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>'),
    school("ut", "ut.svg", "University of Tehran", "Tehran, Iran", "University of Tehran main gate",
           [degree("Jul. 2020 &ndash; May 2023", "M.Sc. in Mechatronics Engineering",
                   [("Lab", "Assistive and Social Robotics Lab, project: AI in medicine (smart stress-tracking wristband)"),
                    ("Thesis", "Multimodal physiological signal fusion for deep-neural-network classification (published in Springer Nature)")])],
           flip=True),
    school("iust", "iust.png", "Iran University of Science and Technology (IUST)", "Tehran, Iran", "Iran University of Science and Technology main gate",
           [degree("Jul. 2016 &ndash; May 2020", "B.Sc. in Mechanical Engineering", [("Focus", "Dynamics, control systems, mechanical design")])]),
]
education = hero("blue", "Education", "Mechanical engineering, mechatronics, robotics and control") + (
    '<section class="band light"><div class="wrap">'
    '<nav class="school-nav"><a href="#stevens">Stevens</a><a href="#ut">University of Tehran</a><a href="#iust">IUST</a></nav>'
    + "".join(schools) + '</div></section>')

page("education.html", "Education", "education", education)

# ------------------------------------------------------------------ SAS Lab
cones = "".join(CONE.format(x=x, y=y) for x, y in ((250, 240), (530, 105), (790, 250)))
sas = hero("blue", "Safe Autonomous Systems (SAS) Lab",
           "Graduate Researcher &middot; Stevens Institute of Technology, Hoboken, NJ &middot; Jan. 2025 &ndash; Present",
           "", '<p class="lead-w">Safe navigation, safe reinforcement learning, and safety mechanisms that check and correct '
               'robot actions and decisions at run time, on aerial and ground robots.</p>') + f'''
<section class="band sky" id="aerial">
  <div class="wrap flightgrid">
    <div class="flighttext">
      <h2>Aerial robots, phase by phase</h2>
      <p class="kicker">One complete autonomy pipeline: a small quadrotor reaches its goal through unknown indoor clutter with a single camera</p>
      <p>Below, the stack is shown as the robot runs it, from the camera image to the motor command. For each phase:
        what I have built, and how I take it further.</p>
      <ol class="pipeline">
        <li><a href="#ph-perception">Perception</a></li><li><a href="#ph-mapping">Mapping &amp; SLAM</a></li>
        <li><a href="#ph-error">Depth error</a></li><li><a href="#ph-decision">Decision</a></li>
        <li><a href="#ph-planning">Planning</a></li><li><a href="#ph-safety">Safety</a></li>
        <li><a href="#ph-deploy">Control &amp; deployment</a></li><li><a href="#ph-eval">Evaluation</a></li>
      </ol>

      <article class="phase reveal" id="ph-perception"><span class="pnum">1</span><div>
        <h3>Robot perception</h3><p class="pq">Turn one camera image into distances the robot can use.</p>
        <div class="pcols"><div><h4>What I have done</h4><ul>
          <li>Metric depth from a single forward camera with a foundation model (Depth Anything V2).</li>
          <li>One-time depth calibration, and a floor mask so the ground is not read as an obstacle.</li>
          <li>Compressed each depth image into five readable range directions, shared by the policy and the safety layers.</li>
        </ul></div><div><h4>How I take it further</h4><ul>
          <li>Fuse camera ranges with IMU and, where the robot carries one, LiDAR.</li>
          <li>Run the same depth pipeline on the VOXL's onboard camera stream.</li>
        </ul></div></div>
        {chips(["Depth Anything V2", "Depth calibration", "OpenCV", "Sensor fusion"])}
      </div></article>

      <article class="phase reveal" id="ph-mapping"><span class="pnum">2</span><div>
        <h3>Mapping, localization &amp; SLAM</h3><p class="pq">Where am I, and where were the obstacles I can no longer see?</p>
        <div class="pcols"><div><h4>What I have done</h4><ul>
          <li>Added a short obstacle memory that feeds the policy and the safety layers, so an obstacle that has just left
            the image is not forgotten.</li>
          <li>Read the VOXL's onboard state-estimate stream into ROS through MAVROS.</li>
        </ul></div><div><h4>How I take it further</h4><ul>
          <li>Anchor the map to an onboard visual-inertial / SLAM pose so it stays consistent on real flights.</li>
          <li>Grow the local map into an occupancy map for longer routes.</li>
        </ul></div></div>
        {chips(["Obstacle memory", "Occupancy mapping", "State estimation", "ROS/ROS2"])}
      </div></article>

      <article class="phase reveal" id="ph-error"><span class="pnum">3</span><div>
        <h3>Depth error</h3><p class="pq">How wrong can the camera's distance be?</p>
        <div class="pcols"><div><h4>What I have done</h4><ul>
          <li>Measured how the error of the estimated depth grows with distance.</li>
          <li>Fitted one depth-error model and used it everywhere: in the memory, the planner and the barrier filter.</li>
        </ul></div><div><h4>How I take it further</h4><ul>
          <li>Refit the depth-error model from real flight data, so the bounds match the hardware camera.</li>
          <li>Use the expected error to adapt speed and safety margins online.</li>
        </ul></div></div>
        {chips(["Error modelling", "Chance constraints", "Robot perception"])}
      </div></article>

      <article class="phase reveal" id="ph-decision"><span class="pnum">4</span><div>
        <h3>Decision making (learned policy)</h3><p class="pq">Which way should the robot move next?</p>
        <div class="pcols"><div><h4>What I have done</h4><ul>
          <li>Trained a PPO reinforcement-learning policy that proposes a body velocity toward the goal from the range
            directions.</li>
          <li>Training in parallel simulation, with reward shaping, curriculum design and warm-started fine-tuning.</li>
          <li>Ablations that measure what each design choice actually adds.</li>
        </ul></div><div><h4>How I take it further</h4><ul>
          <li>Train with the safety layers in the loop (safe RL), so the policy needs fewer corrections.</li>
        </ul></div></div>
        {chips(["PPO", "Stable-Baselines3", "PyTorch", "Reward shaping", "Curriculum design"])}
      </div></article>

      <article class="phase reveal" id="ph-planning"><span class="pnum">5</span><div>
        <h3>Planning</h3><p class="pq">Is the proposed motion likely to hit something in the next moments?</p>
        <div class="pcols"><div><h4>What I have done</h4><ul>
          <li>Built a collision-probability (chance-constrained) motion-primitive planner that scores short candidate
            motions and corrects the policy's proposal.</li>
          <li>The scores use the same fitted depth-error model as the rest of the stack.</li>
        </ul></div><div><h4>How I take it further</h4><ul>
          <li>Extend the scorer to a receding-horizon (MPC) formulation over the same collision-probability cost.</li>
        </ul></div></div>
        {chips(["Motion primitives", "Collision-probability planning", "MPC"])}
      </div></article>

      <article class="phase reveal" id="ph-safety"><span class="pnum">6</span><div>
        <h3>Safety</h3><p class="pq">A last check before any command reaches the motors.</p>
        <div class="pcols"><div><h4>What I have done</h4><ul>
          <li>A control-barrier filter checks every command and corrects it when it would bring the robot too close to an
            obstacle.</li>
          <li>Re-implemented a published high-order CBF quadratic-program (HOCBF-QP) safety filter for a velocity-commanded
            robot as a benchmark.</li>
          <li>Action shielding, plus velocity and output limits, around every learned policy.</li>
        </ul></div><div><h4>How I take it further</h4><ul>
          <li>Carry the barrier filter to the VOXL and the Jackal, with margins for command delay and tracking error.</li>
        </ul></div></div>
        {chips(["CBF / HOCBF", "QP safety filters", "Shielding"])}
      </div></article>

      <article class="phase reveal" id="ph-deploy"><span class="pnum">7</span><div>
        <h3>Control &amp; deployment (sim-to-real)</h3><p class="pq">From simulation to a real robot.</p>
        <div class="pcols"><div><h4>What I have done</h4><ul>
          <li>Brought up the ModalAI VOXL flight stack: ROS&ndash;PX4 communication over MAVROS/MAVLink, onboard camera and
            state-estimate streams, and offboard velocity/position commands for experimental flights.</li>
          <li>Built sim-to-real pipelines with ROS/ROS2: policies and safety filters are trained and tested in simulation
            (gym-pybullet-drones/PyBullet, Gazebo, MuJoCo), then moved to hardware; also used DJI Tello quadrotors.</li>
        </ul></div><div><h4>How I take it further</h4><ul>
          <li>Run the complete stack, phases 1 to 6, on the VOXL for closed-loop flight tests.</li>
          <li>Reuse the same pipeline on the Clearpath Jackal ground robot.</li>
        </ul></div></div>
        {chips(["ModalAI VOXL", "PX4", "MAVROS/MAVLink", "Gazebo", "MuJoCo", "DJI Tello"])}
      </div></article>

      <article class="phase reveal" id="ph-eval"><span class="pnum">8</span><div>
        <h3>Evaluation</h3><p class="pq">Does a change really help? Decide with data.</p>
        <div class="pcols"><div><h4>What I have done</h4><ul>
          <li>Fixed test rooms that are never used in training, comparisons against baseline methods, and failure-mode
            analysis.</li>
          <li>Go/no-go criteria written before each experiment.</li>
          <li>The full stack reached the goal in <span class="stat">72.0%</span> of cluttered flights (64.7% collision-free),
            vs. 28.3% for an end-to-end policy on raw RGB and 61.0% for a keep-out filter that trusts camera ranges as exact;
            71.3% on environments never seen in training.</li>
        </ul></div><div><h4>How I take it further</h4><ul>
          <li>Apply the same metrics and go/no-go rules to real flight trials.</li>
        </ul></div></div>
        {chips(["Held-out testing", "Statistics", "Git", "YAML configs"])}
      </div></article>
    </div>

    <div class="flightlane" aria-hidden="true">
      <div class="stage">
        <div class="drone3d" data-mode="lane" data-model="voxl1"></div>
        <div class="pad"><span>H</span></div>
      </div>
    </div>
  </div>
</section>

<section class="band dark" id="ground">
  <div class="wrap">
    <h2>Ground robots</h2>
    <p class="kicker">Clearpath Jackal: safe navigation on a real ground robot</p>
    <div class="cols">
      <div class="reveal">
        <p>Alongside the quadrotors, I work on a Clearpath Jackal ground robot for safe navigation, safe RL, and safety
          mechanisms that check and correct robot actions and decisions at run time.</p>
        <p>Policies and safety filters are trained and tested in simulation (PyBullet, Gazebo) and then moved to the robot
          with ROS/ROS2, the same sim-to-real path used for the drones.</p>
      </div>
      <div class="reveal">{chips(["ROS/ROS2", "Gazebo", "Safety filters", "Safe RL", "Sim-to-real"])}</div>
    </div>
    <div class="arena" id="arena">
      <svg viewBox="0 0 1000 360" role="img" aria-label="Animation: the Jackal drives around traffic cones to a goal flag">
        <path id="jpath" d="M70,190 C170,40 330,40 400,170 S580,330 660,190 S840,40 930,170" fill="none" stroke="rgba(255,255,255,0.16)" stroke-width="3" stroke-dasharray="10 10"/>
        <path id="jtrail" d="M70,190 C170,40 330,40 400,170 S580,330 660,190 S840,40 930,170" fill="none" stroke="#4fc3f7" stroke-width="4" stroke-linecap="round"/>
        {cones}
        <g transform="translate(955,150)"><rect x="-2" y="-30" width="4" height="62" fill="#ddd"/><path d="M2,-30 L38,-20 L2,-10 Z" fill="#4caf50"/>
          <text x="-20" y="52" fill="#cfd8dc" font-size="16" font-family="system-ui, sans-serif">goal</text></g>
        <g id="jackalbot"><g transform="scale(0.42)">{jackal_group()}</g></g>
      </svg>
      <button class="replay" id="replay" type="button">&#8635; Replay</button>
    </div>
    <p class="note">Illustration: the Jackal keeps outside the dashed keep-out circles around each cone.</p>
  </div>
</section>

<section class="band white interests" id="interests"><div class="wrap reveal">
  <h2>Research interests</h2>
  {chips(["Safe Reinforcement Learning", "Safe Autonomous Systems", "Aerial and Mobile Robotics", "Robot Perception",
          "Sim-to-Real Transfer", "Control Barrier Functions and MPC", "Embedded AI", "Industrial Automation and Mechatronics"])}
</div></section>

<section class="band light"><div class="wrap reveal">
  <h2>Selected publications</h2>
  <ol class="pubs">
    <li>&ldquo;Goal-Directed Monocular Navigation for a Micro-Aerial Vehicle in Unknown Indoor Clutter,&rdquo;
      <span class="venue">IEEE SoutheastCon 2027</span>. <span class="tag">Accepted</span></li>
  </ol>
  {PUB_NOTE}
</div></section>
'''
page("sas-lab.html", "SAS Lab: aerial and ground robots", "academic", sas, (ACADEMIC, "sas-lab.html"))

# ------------------------------------------------------------------ ASR Lab
wrist = '''<svg viewBox="0 0 420 380"><rect x="150" y="10" width="120" height="360" rx="40" fill="#2b2f36"/>
  <rect x="160" y="10" width="100" height="360" rx="34" fill="#353a42"/><rect x="95" y="105" width="230" height="170" rx="34" fill="#111"/>
  <rect x="108" y="118" width="204" height="144" rx="24" fill="#0d1b2a"/><clipPath id="screen"><rect x="114" y="150" width="192" height="80"/></clipPath>
  <g clip-path="url(#screen)"><path class="wave" fill="none" stroke="#ff5c5c" stroke-width="3" stroke-linejoin="round"
  d="M114,200 h20 l8,-34 l10,52 l8,-22 h14 q10,-8 20,0 h20 l8,-34 l10,52 l8,-22 h14 q10,-8 20,0 h20 l8,-34 l10,52 l8,-22 h14 q10,-8 20,0 h20 l8,-34 l10,52 l8,-22 h14 q10,-8 20,0 h20"/></g>
  <text x="126" y="142" fill="#9fb3c8" font-size="14" font-family="system-ui, sans-serif">PPG &#183; GSR &#183; ACC</text>
  <text x="126" y="252" fill="#7CFFB2" font-size="14" font-family="system-ui, sans-serif">on-device CNN</text>
  <circle cx="290" cy="247" r="6" fill="#7CFFB2"><animate attributeName="opacity" values="1;0.2;1" dur="1.4s" repeatCount="indefinite"/></circle></svg>'''
asr = hero("red", "Assistive and Social Robotics (ASR) Lab",
           "Research Assistant &middot; AI in Medicine, Smart Wearables &amp; Embedded AI &middot; University of Tehran &middot; Jul. 2020 &ndash; May 2023",
           wrist) + f'''
<section class="band white"><div class="wrap cols">
  <div class="reveal">
    <h2>Smart stress-tracking wristband</h2>
    <p>A wristband that tracks a person's stress: an AI classifier fuses PPG, GSR, and accelerometer signals and runs in real
      time on the wristband's microcontroller, without a phone or cloud (<span class="stat">95.9% accuracy</span>; published in
      Springer Nature). My M.Sc. thesis was on multimodal physiological signal fusion for deep-neural-network
      classification.</p>
    <h4 class="sub">How it was built</h4>
    {steps([("Sense", "PPG, GSR, and accelerometer signals from the wrist."),
            ("Clean", "preprocessing and fusion pipelines (continuous wavelet transform, Kalman filtering) robust to motion artefacts and sensor noise."),
            ("Learn", "compared CNN, CNN-MLP, and transfer-learning (VGG16) models for stress classification."),
            ("Deploy", "compressed the CNNs to run on low-power microcontrollers (ARM Cortex, ESP32; 2&nbsp;MB Flash) for on-device inference."),
            ("Extend", "contributed to PPG-based respiratory-event estimation.")])}
  </div>
  <div class="reveal">
    <h4 class="sub">Skills I gained</h4>
    {chips(["Biosignal processing", "Wavelet transform", "Kalman filtering", "Multimodal fusion", "CNNs &amp; transfer learning",
            "Model compression", "Embedded AI (ARM, ESP32)", "Scientific writing"])}
    <div class="card light-card">
      <p>In the same lab I also designed the control system of a multi-axis 3D bio-printer; see
        <a href="bioprinter.html">3D bio-printer controller</a>.</p>
    </div>
  </div>
</div></section>

<section class="band light"><div class="wrap reveal">
  <h2>Selected publications</h2>
  <ol class="pubs">
    <li>{ME}, B. Tarvirdizadeh, K. Alipour, M. Ghamari, &ldquo;Multimodal Signal Fusion for Stress Detection Using Deep Neural
      Networks,&rdquo; <span class="venue">Signal, Image and Video Processing</span> (Springer Nature), vol. 19, no. 13, 2025.</li>
    <li>{ME}, A. Rostami, et al., &ldquo;Real-Time Stress Detection via PPG Signals: CWT and CNN on Resource-Constrained
      Microcontrollers,&rdquo; <span class="venue">IEEE ICEE</span>, 2024.</li>
    <li>{ME} et al., &ldquo;CWT and VGG16 Deep Neural Network for Stress Classification in PPG Signals,&rdquo;
      <span class="venue">ICCIA</span>, 2023.</li>
    <li>{ME}, K. Motaman, et al., &ldquo;Stress Detection Using PPG Signal and Combined Deep CNN-MLP Network,&rdquo;
      <span class="venue">ICBME</span>, 2022.</li>
  </ol>
  {PUB_NOTE}
</div></section>
'''
page("asr-lab.html", "ASR Lab: wearable AI", "academic", asr, (ACADEMIC, "asr-lab.html"))

# ------------------------------------------------------------------ Teaching
board = '''<svg viewBox="0 0 400 300"><rect x="20" y="20" width="360" height="220" rx="10" fill="#1e4d3a" stroke="#8d6e63" stroke-width="12"/>
  <g fill="none" stroke="#e8f5e9" stroke-width="3" stroke-linecap="round" class="chalk">
  <path d="M60,190 C110,60 170,60 220,130 S320,200 350,80"/><path d="M60,200 H350 M60,200 V60"/>
  <text x="250" y="70" fill="#e8f5e9" stroke="none" font-size="26" font-family="Georgia, serif">&#916;U = Q &#8722; W</text></g>
  <rect x="150" y="240" width="100" height="10" rx="3" fill="#8d6e63"/></svg>'''
teaching = hero("teal", "Teaching", "Teaching assistant in thermodynamics, physics, fluid mechanics and control", board) + '''
<section class="band white"><div class="wrap">
  <div class="timeline">
    <div class="tl reveal withphoto"><img class="tlphoto" src="img/campus/stevens.webp" alt="" loading="lazy"><div><span class="when">Jan. 2026 &ndash; May 2026</span><h3>Teaching Assistant, ENGR 234: Thermodynamics</h3><p class="meta">Stevens Institute of Technology</p></div></div>
    <div class="tl reveal withphoto"><img class="tlphoto" src="img/campus/ut.webp" alt="" loading="lazy"><div><span class="when">Jul. 2021 &ndash; Jan. 2022</span><h3>Teaching Assistant, Physics II</h3><p class="meta">University of Tehran</p></div></div>
    <div class="tl reveal withphoto"><img class="tlphoto" src="img/campus/iust.webp" alt="" loading="lazy"><div><span class="when">2019 &ndash; 2020</span><h3>Teaching Assistant, Fluid Mechanics II &amp; LTI Control</h3><p class="meta">Iran University of Science and Technology (IUST)</p></div></div>
  </div>
  <p class="note-s">Stevens photo: Jeffrey Vock Photography, <a href="https://commons.wikimedia.org/wiki/File:EAS_Hall_SIT.jpg">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>.</p>
</div></section>
'''
page("teaching.html", "Teaching", "academic", teaching, (ACADEMIC, "teaching.html"))

# ------------------------------------------------------------------ Innodiba
gears = '''<svg viewBox="0 0 400 360"><g class="spin"><path fill="#90a4ae" d="M150,70 l12,0 4,20 a62,62 0 0 1 18,8 l17,-12 9,9 -12,17 a62,62 0 0 1 8,18 l20,4 0,12 -20,4 a62,62 0 0 1 -8,18 l12,17 -9,9 -17,-12 a62,62 0 0 1 -18,8 l-4,20 -12,0 -4,-20 a62,62 0 0 1 -18,-8 l-17,12 -9,-9 12,-17 a62,62 0 0 1 -8,-18 l-20,-4 0,-12 20,-4 a62,62 0 0 1 8,-18 l-12,-17 9,-9 17,12 a62,62 0 0 1 18,-8 z" transform="translate(-6,0)"/><circle cx="150" cy="156" r="22" fill="#1d2736"/></g>
  <g class="spin rev"><path fill="#ffb74d" d="M262,190 l9,0 3,14 a46,46 0 0 1 13,6 l12,-9 7,7 -9,12 a46,46 0 0 1 6,13 l14,3 0,9 -14,3 a46,46 0 0 1 -6,13 l9,12 -7,7 -12,-9 a46,46 0 0 1 -13,6 l-3,14 -9,0 -3,-14 a46,46 0 0 1 -13,-6 l-12,9 -7,-7 9,-12 a46,46 0 0 1 -6,-13 l-14,-3 0,-9 14,-3 a46,46 0 0 1 6,-13 l-9,-12 7,-7 12,9 a46,46 0 0 1 13,-6 z" transform="translate(-4,0)"/><circle cx="262" cy="244" r="15" fill="#1d2736"/></g>
  <rect x="40" y="318" width="320" height="16" rx="8" fill="#546e7a"/><g fill="#cfd8dc"><circle cx="60" cy="326" r="5"/><circle cx="120" cy="326" r="5"/><circle cx="180" cy="326" r="5"/><circle cx="240" cy="326" r="5"/><circle cx="300" cy="326" r="5"/><circle cx="340" cy="326" r="5"/></g></svg>'''
innodiba = hero("slate", "Innodiba GmbH",
                "Technical Team Lead, Industrial Automation &amp; Process Equipment Engineering &middot; Vienna, Austria &middot; 2019 &ndash; Nov. 2024",
                gears) + f'''
<section class="band white"><div class="wrap cols">
  <div class="reveal">
    <p class="lead">I led the technical team on engineering projects for <strong>cement plants</strong> and <strong>machining
      plants</strong>: <span class="stat">25+ projects</span> covering mechatronic system design, servo-drive commissioning,
      sensor&ndash;actuator integration, PLC programming, and industrial robot deployment, which reduced downtime by
      <span class="stat">30%</span>.</p>
    <h4 class="sub">How a project ran</h4>
    {steps([("Analyse", "study the existing process sections and identify bottlenecks and equipment needs."),
            ("Propose", "equipment selections and complete processing-line configurations."),
            ("Specify", "equipment specification, and supplier and product selection."),
            ("Deliver", "installation planning, commissioning support, and replacement and after-sales service programmes."),
            ("Communicate", "technical proposals and reports for clients, and coordination between clients, suppliers, and installation teams.")])}
  </div>
  <div class="reveal">
    <h4 class="sub">Equipment and products</h4>
    <p>Siemens, SEW-Eurodrive, Honeywell, Shell, ABB, and Schneider Electric: drives and gear motors, PLCs and automation
      components, instrumentation and process control, and industrial lubricants.</p>
    <h4 class="sub">Skills I gained</h4>
    {chips(["Team leadership", "PLC programming", "Servo-drive commissioning", "Process-line design", "Industrial robot deployment",
            "Technical consulting", "Client &amp; supplier coordination"])}
  </div>
</div></section>
'''
page("innodiba.html", "Innodiba GmbH", "industry", innodiba, (INDUSTRY, "innodiba.html"))

# ------------------------------------------------------------------ Solar robot
solar_svg = '''<svg viewBox="0 0 460 330" id="solarsvg">
  <g class="spin" style="animation-duration:20s"><circle cx="390" cy="60" r="30" fill="#fff3c4"/>
    <g stroke="#fff3c4" stroke-width="4" stroke-linecap="round"><line x1="390" y1="12" x2="390" y2="22"/><line x1="390" y1="98" x2="390" y2="108"/><line x1="342" y1="60" x2="352" y2="60"/><line x1="428" y1="60" x2="438" y2="60"/>
    <line x1="356" y1="26" x2="363" y2="33"/><line x1="417" y1="87" x2="424" y2="94"/><line x1="356" y1="94" x2="363" y2="87"/><line x1="417" y1="33" x2="424" y2="26"/></g></g>
  <g transform="translate(20,130)">
    <rect x="0" y="0" width="420" height="120" rx="6" fill="#163a6b" stroke="#c9d6e8" stroke-width="4"/>
    <g stroke="#3d6fb0" stroke-width="2"><line x1="70" y1="0" x2="70" y2="120"/><line x1="140" y1="0" x2="140" y2="120"/><line x1="210" y1="0" x2="210" y2="120"/><line x1="280" y1="0" x2="280" y2="120"/><line x1="350" y1="0" x2="350" y2="120"/><line x1="0" y1="40" x2="420" y2="40"/><line x1="0" y1="80" x2="420" y2="80"/></g>
    <clipPath id="dirty"><rect id="dirtclip" x="0" y="0" width="420" height="120"/></clipPath>
    <g clip-path="url(#dirty)" fill="#a87a45" opacity="0.85"><rect x="2" y="2" width="416" height="116" fill="#9c7444" opacity="0.45"/>
      <circle cx="40" cy="30" r="14"/><circle cx="95" cy="85" r="18"/><circle cx="150" cy="40" r="11"/><circle cx="205" cy="95" r="15"/><circle cx="255" cy="25" r="17"/><circle cx="300" cy="70" r="12"/><circle cx="345" cy="100" r="16"/><circle cx="395" cy="35" r="13"/></g>
    <g id="cleaner"><rect x="-6" y="-14" width="44" height="148" rx="8" fill="#eceff1" stroke="#455a64" stroke-width="3"/><rect x="34" y="-6" width="10" height="132" rx="4" fill="#26c6da"/>
      <circle cx="16" cy="-14" r="7" fill="#37474f"/><circle cx="16" cy="134" r="7" fill="#37474f"/></g>
  </g>
  <rect x="20" y="270" width="420" height="10" rx="5" fill="rgba(255,255,255,0.3)"/><rect id="outbar" x="20" y="270" width="120" height="10" rx="5" fill="#fff"/>
  <text x="20" y="300" fill="#fff" font-size="13" font-family="system-ui, sans-serif">panel output</text></svg>'''
solar = hero("sand", "Solar-panel cleaning robot", "Industry project for a private solar-panel manufacturer &middot; 2019", solar_svg) + f'''
<section class="band white"><div class="wrap cols">
  <div class="reveal">
    <p class="lead">In desert, dusty, and muddy sites, dust and mud reduce panel output and manual cleaning is costly. I
      designed and prototyped a wheeled robot that cleans photovoltaic panels in these conditions.</p>
    <h4 class="sub">How it was built</h4>
    {steps([("Problem", "dust and mud on the panels reduced output, and manual cleaning was costly."),
            ("Mechanical design", "the mechanics of a wheeled cleaning robot."),
            ("Drive and cleaning mechanism", "designed the drive and the cleaning mechanism of the prototype."),
            ("Control", "worked on the control of the prototype."),
            ("Result", "the design won the project for the team.")])}
  </div>
  <div class="reveal">
    <h4 class="sub">Skills I gained</h4>
    {chips(["Mechanical design", "Drive mechanisms", "Mobile robot control", "Prototyping", "Design for harsh environments", "Teamwork"])}
  </div>
</div></section>
'''
page("solar-robot.html", "Solar-panel cleaning robot", "industry", solar, (INDUSTRY, "solar-robot.html"))

# ------------------------------------------------------------------ Bio-printer
printer_svg = '''<svg viewBox="0 0 420 380" id="printer">
  <rect x="40" y="20" width="14" height="300" fill="#cfd8dc"/><rect x="366" y="20" width="14" height="300" fill="#cfd8dc"/>
  <rect x="30" y="20" width="360" height="14" rx="4" fill="#eceff1"/><rect x="60" y="300" width="300" height="20" rx="4" fill="#90a4ae"/>
  <rect x="80" y="230" width="260" height="70" rx="6" fill="#b2dfdb" opacity="0.35"/>
  <path id="lattice" fill="none" stroke="#ffe082" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"
    d="M100,250 H320 V262 H100 V274 H320 V286 H100 M112,286 V250 H124 V286 H136 V250 H148 V286 H160 V250 H172 V286 H184 V250 H196 V286 H208 V250 H220 V286 H232 V250 H244 V286 H256 V250 H268 V286 H280 V250 H292 V286 H304 V250"/>
  <g id="gantry"><rect x="54" y="120" width="312" height="12" rx="3" fill="#eceff1"/></g>
  <g id="nozzle"><rect x="-22" y="-74" width="44" height="40" rx="6" fill="#37474f"/><rect x="-14" y="-34" width="28" height="22" fill="#e53935"/><path d="M-8,-12 L8,-12 L2,0 L-2,0 Z" fill="#b0bec5"/></g>
  <g font-family="system-ui, sans-serif" font-size="12" fill="#e0f2f1">
    <text x="300" y="60">T</text><rect x="314" y="50" width="56" height="10" rx="5" fill="rgba(255,255,255,0.2)"/><rect id="barT" x="314" y="50" width="40" height="10" rx="5" fill="#ff8a65"/><line x1="356" y1="46" x2="356" y2="64" stroke="#fff" stroke-dasharray="2 2"/>
    <text x="300" y="84">P</text><rect x="314" y="74" width="56" height="10" rx="5" fill="rgba(255,255,255,0.2)"/><rect id="barP" x="314" y="74" width="30" height="10" rx="5" fill="#4fc3f7"/><line x1="350" y1="70" x2="350" y2="88" stroke="#fff" stroke-dasharray="2 2"/>
    <text x="300" y="104" font-size="10" opacity="0.8">PID &#8594; setpoint</text></g></svg>'''
bio = hero("teal", "3D bio-printer controller",
           "Built during my M.Sc. in Mechatronics Engineering &middot; Assistive and Social Robotics Lab", printer_svg) + f'''
<section class="band white"><div class="wrap cols">
  <div class="reveal">
    <p class="lead">A multi-axis 3D bio-printer for soft biomaterials. Printing them well needs the nozzle temperature and
      the extrusion pressure to stay steady while the nozzle follows the print path. I designed and implemented the
      printer's control system.</p>
    <h4 class="sub">How it was built</h4>
    {steps([("Concept and mechanical design", "mechanical assemblies, enclosures, mounts, and sensor housings in SolidWorks."),
            ("Prototyping", "3D-printed prototypes, then assembly of the mechanical, sensing, and control subsystems."),
            ("Closed-loop control", "PID control of nozzle temperature and extrusion pressure, coordinated with the multi-axis print trajectory."),
            ("Integration", "sensors, heaters, and pressure actuators wired into one controller."),
            ("Testing", "iterative testing and troubleshooting for stable, repeatable printing.")])}
  </div>
  <div class="reveal">
    <h4 class="sub">Skills I gained</h4>
    {chips(["PID control", "Temperature &amp; pressure control", "Multi-axis trajectory control", "Sensor&ndash;actuator integration",
            "SolidWorks", "3D printing &amp; prototyping", "Mechatronic design"])}
  </div>
</div></section>
'''
page("bioprinter.html", "3D bio-printer controller", "industry", bio, (INDUSTRY, "bioprinter.html"))

# ------------------------------------------------------------------ Publications
# Newest first. Figures: own figures from the two 2027 papers; the stress-detection papers use method
# illustrations drawn by tools/pubfigs.py from synthetic signals (not results from the papers).
ME = "Y. Hasanpoor"
PUBS = [
    (2027, dict(title="Goal-Directed Monocular Navigation for a Micro-Aerial Vehicle in Unknown Indoor Clutter",
                authors="", venue="IEEE SoutheastCon 2027", status="Accepted",
                img="pub_secon.webp", fig="paper",
                video="goal-directed.mp4", poster="vid_secon.webp", vlen="1:20", vnote="Video demonstration, no sound",
                abstract="A small quadrotor flies to a goal through unknown indoor clutter with only one forward camera. "
                         "Each image becomes metric depth (Depth Anything V2) and five range readings; a learned policy "
                         "proposes a velocity, and a short memory, a motion-primitive scorer and a control-barrier filter "
                         "keep it off obstacles. In simulation it reaches the goal in 72.0% of cluttered flights, versus "
                         "28.3% for a policy trained on raw images.")),
    (2025, dict(title="Multimodal signal fusion for stress detection using deep neural networks: a novel approach for "
                      "converting 1D signals to unified 2D images",
                authors="Y. Hasanpoor, B. Tarvirdizadeh, K. Alipour, M. Ghamari",
                venue="Signal, Image and Video Processing (Springer Nature), vol. 19, no. 13, art. 1129",
                doi="10.1007/s11760-025-04734-z", pub="Springer", img="pub_fusion.webp", video="multimodal-fusion.mp4", yt="qA3E41EuP4c", poster="vid_fusion.webp",
                vlen="1:29", vnote="Short explanation, with sound", vtt="multimodal-fusion.vtt",
                abstract="PPG, skin-response (GSR) and acceleration signals are fused into 2D image matrices so a CNN can "
                         "learn timing and cross-signal patterns together. Re-ordering the fused signals into several "
                         "formats and training in stages raises test accuracy from 92.57% to 95.86%.")),
    (2024, dict(title="Real-Time Stress Detection via Photoplethysmogram Signals: Implementation of a Combined Continuous "
                      "Wavelet Transform and Convolutional Neural Network on Resource-Constrained Microcontrollers",
                authors="Y. Hasanpoor, A. Rostami, B. Tarvirdizadeh, K. Alipour, M. Ghamari",
                venue="32nd International Conference on Electrical Engineering (ICEE)",
                doi="10.1109/ICEE63041.2024.10668302", pub="IEEE Xplore", img="pub_mcu.webp", video="stress-microcontroller.mp4", yt="-UyShtSR6iQ", poster="vid_mcu.webp",
                vlen="1:09", vnote="Short explanation, with sound", vtt="stress-microcontroller.vtt",
                abstract="A CNN on wavelet images of wrist PPG detects stress with 93.7% accuracy on WESAD. Pruning and "
                         "quantization shrink it to 1.6 MB so it runs on a microcontroller with 2 MB flash and 512 KB RAM.")),
    (2023, dict(title="Continuous Wavelet Transformation and VGG16 Deep Neural Network for Stress Classification in PPG Signals",
                authors="Y. Hasanpoor, B. Tarvirdizadeh, K. Alipour, M. Ghamari",
                venue="9th International Conference on Control, Instrumentation and Automation (ICCIA)",
                doi="10.1109/ICCIA61416.2023.10506323", pub="IEEE Xplore", img="pub_vgg.webp", video="wavelet-vgg16.mp4", yt="iWlw4M4w3AU", poster="vid_vgg.webp",
                vlen="1:16", vnote="Short explanation, with sound", vtt="wavelet-vgg16.vtt",
                abstract="PPG signals are cleaned with a Kalman filter, turned into continuous-wavelet images and "
                         "classified with VGG16, reaching up to 98% training accuracy across stress scenarios.")),
    (2023, dict(title="Wavelet-Based Analysis of Photoplethysmogram for Stress Detection Using Convolutional Neural Networks",
                authors="Y. Hasanpoor, B. Tarvirdizadeh, K. Alipour, M. Ghamari",
                venue="11th RSI International Conference on Robotics and Mechatronics (ICRoM)",
                doi="10.1109/ICRoM60803.2023.10412512", pub="IEEE Xplore", img="pub_wavelet.webp", video="wavelet-cnn.mp4", yt="SpVDqUsL9NQ", poster="vid_wav.webp",
                vlen="1:11", vnote="Short explanation, with sound", vtt="wavelet-cnn.vtt",
                abstract="Stress and meditation states are recognised from PPG using wavelet transforms, Kalman filtering "
                         "and a CNN, with about 95.6% test accuracy on the WESAD dataset.")),
    (2022, dict(title="Stress Detection Using PPG Signal and Combined Deep CNN-MLP Network",
                authors="Y. Hasanpoor, K. Motaman, B. Tarvirdizadeh, K. Alipour, M. Ghamari",
                venue="29th Iranian Conference on Biomedical Engineering (ICBME)",
                doi="10.1109/ICBME57741.2022.10052957", pub="IEEE Xplore", img="pub_cnnmlp.webp", video="cnn-mlp.mp4", yt="Lc-YYQrOtIo", poster="vid_mlp.webp",
                vlen="1:12", vnote="Short explanation, with sound", vtt="cnn-mlp.vtt",
                abstract="A combined CNN and MLP network detects stress from PPG on the UBFC-Phys dataset, with about "
                         "82% accuracy.")),
    (2022, dict(title="Stress Assessment with Convolutional Neural Network Using PPG Signals",
                authors="Y. Hasanpoor, B. Tarvirdizadeh, K. Alipour, M. Ghamari",
                venue="10th RSI International Conference on Robotics and Mechatronics (ICRoM)",
                doi="10.1109/ICRoM57054.2022.10025071", pub="IEEE Xplore", img="pub_rawppg.webp", video="raw-ppg-cnn.mp4", yt="E9N7t6aFBIU", poster="vid_cnn.webp",
                vlen="1:21", vnote="Short explanation, with sound", vtt="raw-ppg-cnn.vtt",
                abstract="An adaptive CNN with an MLP head separates normal from stressful events directly from raw PPG "
                         "signals of the WESAD dataset, with 96.7% accuracy.")),
    (2022, dict(title="Respiratory Events Estimation From PPG Signals Using a Simple Peak Detection Algorithm",
                authors="M. Suleman, K. Motaman, Y. Hasanpoor, M. Ghamari, K. Alipour, M. Zadeh",
                venue="29th Iranian Conference on Biomedical Engineering (ICBME)",
                doi="10.1109/ICBME57741.2022.10052943", pub="IEEE Xplore", img="pub_resp.webp", video="respiratory-events.mp4", poster="vid_resp.webp",
                vlen="1:08", vnote="Short explanation, with sound", vtt="respiratory-events.vtt",
                abstract="A simple peak-detection method finds when each breath happens from a PPG signal, not only the "
                         "breathing rate.")),
]


def pubcard(p):
    au = p["authors"].replace(ME, "<strong>" + ME + "</strong>")
    aup = '<p class="pau">' + au + "</p>" if au else ""      # unpublished papers are listed without authors
    link = "https://doi.org/" + p["doi"] if p.get("doi") else None
    badge = f'<span class="pbadge {"acc" if p.get("status") == "Accepted" else "rev"}">{p["status"]}</span>' if p.get("status") else ""
    cap = "Figure from the paper" if p.get("fig") == "paper" else "Illustration of the method"
    img = f'<img src="img/pubs/{p["img"]}" alt="" loading="lazy">'
    fig = (f'<a class="pfig" href="{link}" target="_blank" rel="noopener">{img}</a>' if link
           else f'<span class="pfig">{img}</span>') + f'<span class="pcap">{cap}</span>'
    if p.get("video"):                                   # the picture becomes a play button that opens the player
        # "yt" = YouTube id: the player uses YouTube, and the copy in video/ stays as the fallback
        yt = f' data-yt="{p["yt"]}"' if p.get("yt") else ""
        vtt = f' data-vtt="video/{p["vtt"]}"' if p.get("vtt") else ""
        fig = (f'<button type="button" class="pfig pvid" data-video="video/{p["video"]}"{vtt}{yt} data-title="{p["title"]}" '
               f'aria-label="Play video: {p["title"]}"><img src="img/pubs/{p["poster"]}" alt="" loading="lazy">'
               f'<i class="pplay" aria-hidden="true"></i><span class="plen">{p["vlen"]}</span></button>'
               f'<span class="pcap">{p["vnote"]}</span>')
    title = (f'<a href="{link}" target="_blank" rel="noopener">{p["title"]}</a>' if link else p["title"])
    more = (f'<a class="btn-doi" href="{link}" target="_blank" rel="noopener">Read on {p["pub"]} &#8599;</a>'
            f'<span class="doi">DOI: {p["doi"]}</span>') if link else '<span class="doi">DOI will be added when published</span>'
    return (f'<article class="pcard reveal"><div class="pfigwrap">{fig}</div><div class="pbody">'
            f'<h3>{title}</h3>{aup}<p class="pven"><em>{p["venue"]}</em> {badge}</p>'
            f'<p class="pabs">{p["abstract"]}</p><div class="pmore">{more}</div></div></article>')


years = sorted({y for y, _ in PUBS}, reverse=True)
pub_body = "".join(
    f'<section class="pyear"><h2 class="ylabel">{y}{" &middot; forthcoming" if y == 2027 else ""}</h2>'
    + "".join(pubcard(p) for yy, p in PUBS if yy == y) + '</section>' for y in years)
publications = f'''
<header class="band blue"><div class="wrap">
  <h1>Publications</h1>
  <p class="lead">From wearable stress detection to camera-only navigation of aerial robots. Newest first; click a title to
    open it at the publisher.</p>
  <div class="ynav">{"".join(f'<a href="#y{y}">{y}</a>' for y in years)}</div>
</div></header>
<section class="band light"><div class="wrap pubwrap">
{pub_body.replace('<section class="pyear"><h2 class="ylabel">', '<section class="pyear"><h2 class="ylabel">')}
<p class="note-s">Also on <a href="{SCHOLAR}">Google Scholar</a>.</p>
</div></section>
'''
for y in years:
    publications = publications.replace(f'<section class="pyear"><h2 class="ylabel">{y}', f'<section class="pyear" id="y{y}"><h2 class="ylabel">{y}', 1)
page("publications.html", "Publications", "publications", publications,
     desc="Publications of Yasin Hasanpoor: safe vision-based navigation of aerial robots and deep-learning stress detection from wearable signals.")



# ------------------------------------------------------------------ Contact
contact = hero("blue", "Contact", ADDRESS, '<figure class="portrait red-fade"><img src="img/yasin-red.webp" alt="Yasin Hasanpoor" width="455" height="563"></figure>') + f'''
<section class="band white"><div class="wrap">
  <div class="contactgrid">
    <a class="ccard reveal" href="mailto:{EMAIL}"><span class="ci">&#9993;</span><strong>Email</strong><span>{EMAIL}</span></a>
    <a class="ccard reveal" href="{SCHOLAR}"><span class="ci">&#127891;</span><strong>Google Scholar</strong><span>Publications and citations</span></a>
    <a class="ccard reveal" href="{LINKEDIN}"><span class="ci">in</span><strong>LinkedIn</strong><span>yasin-hasanpoor-366a53179</span></a>
    <a class="ccard reveal" href="files/Yasin_Hasanpoor_CV.pdf"><span class="ci">&#128196;</span><strong>CV</strong><span>Download PDF</span></a>
  </div>
</div></section>
'''
page("contact.html", "Contact", "contact", contact)


# ------------------------------------------------------------------ sitemap / robots
with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "".join("  <url><loc>%s</loc></url>\n" % u for u in PAGES) + "</urlset>\n")
with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write("User-agent: *\nAllow: /\nSitemap: %ssitemap.xml\n" % SITE)
print("wrote sitemap.xml, robots.txt")
