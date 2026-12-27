
import "./About.css";
import {
  GraduationCap,
  Brain,
  ShieldCheck,
  MapPin,
  Sparkles,
  Code2,
  Compass
} from "lucide-react";

function About() {
  const highlights = [
    {
      icon: <GraduationCap className="h-icon" />,
      title: "BE – CSE (Data Science)",
      subtitle: "SJB Institute of Technology",
      detail: "CGPA: 9.83 • Class of 2028"
    },
    {
      icon: <Brain className="h-icon" />,
      title: "Data Science & AI",
      subtitle: "Machine Learning & Analytics",
      detail: "Predictive Modeling & NLP"
    },
    {
      icon: <ShieldCheck className="h-icon" />,
      title: "Cybersecurity & Security",
      subtitle: "Network Intrusion Detection",
      detail: "Threat analysis & secure coding"
    },
    {
      icon: <MapPin className="h-icon" />,
      title: "Bengaluru, India",
      subtitle: "Karnataka, India",
      detail: "Open to Internships & Roles"
    }
  ];

  return (
    <section id="about" className="about-section">
      <div className="about-container">
        <div className="section-heading">
          <span className="section-tag">
            <Sparkles size={14} /> GET TO KNOW ME
          </span>

          <h2>About <span>Me</span></h2>

          <p className="section-subtitle">
            Curious data science student blending analytical depth with modern software solutions.
          </p>
        </div>

        <div className="about-grid">
          <div className="about-text-column">
            <div className="about-bio-card">
              <div className="bio-badge">
                <Compass size={16} />
                <span>My Background & Journey</span>
              </div>

              <h3>
                Transforming complex data into intelligent, actionable insights.
              </h3>

              <p>
                Hello! I'm <strong>Lakshitha C.</strong>, an undergraduate pursuing my Bachelor of Engineering in
                <strong> Computer Science and Engineering (Data Science)</strong> at
                <strong> SJB Institute of Technology</strong>, Bengaluru (Expected Graduation: 2028).
              </p>

              <p>
                My academic journey is anchored by strong analytical foundations
                (<strong>CGPA: 9.83</strong>) and a passion for exploring
                <strong> Machine Learning</strong>, <strong>Artificial Intelligence</strong>,
                <strong>Natural Language Processing</strong>, and <strong>Cybersecurity</strong>.
              </p>

              <p>
                I thrive on taking real-world problems—whether it is securing network traffic against intrusions,
                analyzing resumes with NLP, or categorizing large text corpora—and designing reliable algorithms
                and intuitive applications using Python, Scikit-learn, and Streamlit.
              </p>

              <div className="about-quick-specs">
                <div className="spec-item">
                  <span className="spec-label">College</span>
                  <span className="spec-val">SJB Institute of Technology</span>
                </div>

                <div className="spec-item">
                  <span className="spec-label">Degree</span>
                  <span className="spec-val">BE – CSE (Data Science)</span>
                </div>

                <div className="spec-item">
                  <span className="spec-label">Current CGPA</span>
                  <span className="spec-val highlight-cyan">9.83</span>
                </div>

                <div className="spec-item">
                  <span className="spec-label">Location</span>
                  <span className="spec-val">Bengaluru, Karnataka, India</span>
                </div>
              </div>
            </div>
          </div>

          <div className="about-cards-column">
            <div className="about-highlights-grid">
              {highlights.map((item, idx) => (
                <div className="about-highlight-card" key={idx}>
                  <div className="highlight-icon-wrapper">
                    {item.icon}
                  </div>

                  <h4>{item.title}</h4>
                  <p className="highlight-subtitle">{item.subtitle}</p>
                  <span className="highlight-detail">{item.detail}</span>
                </div>
              ))}
            </div>

            <div className="about-philosophy-card">
              <div className="philosophy-icon">
                <Code2 size={24} />
              </div>

              <div className="philosophy-content">
                <h4>Continuous Learning & Engineering Rigor</h4>
                <p>
                  "Always learning, building and exploring new possibilities through technology—combining foundational mathematics with clean, scalable code."
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

export default About;
