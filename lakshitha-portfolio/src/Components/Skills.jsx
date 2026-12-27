import "./Skills.css";
import { Code, Wrench, Brain, Cpu } from "lucide-react";

function Skills() {
  const skillCategories = [
    {
      title: "Programming Languages",
      icon: <Code size={22} />,
      accent: "cyan",
      description:
        "Core languages used for data analysis, software engineering, and database management.",
      skills: ["Python", "Java", "C", "SQL"]
    },
    {
      title: "Tools & Technologies",
      icon: <Wrench size={22} />,
      accent: "teal",
      description:
        "Libraries, development tools, and platforms utilized across my data science workflows.",
      skills: [
        "Pandas",
        "NumPy",
        "Scikit-learn",
        "Streamlit",
        "Git",
        "GitHub",
        "Jupyter Notebook",
        "VS Code"
      ]
    },
    {
      title: "Areas of Interest",
      icon: <Brain size={22} />,
      accent: "purple",
      description:
        "Core domains and problem-solving verticals that ignite my technical curiosity.",
      skills: [
        "Data Science",
        "Machine Learning",
        "Data Analytics",
        "Artificial Intelligence",
        "Natural Language Processing",
        "Cybersecurity"
      ]
    }
  ];

  return (
    <section id="skills" className="skills-section">
      <div className="skills-container">
        <div className="section-heading">
          <span className="section-tag">
            <Cpu size={14} /> TECHNICAL EXPERTISE
          </span>

          <h2>
            Skills & <span>Capabilities</span>
          </h2>

          <p className="section-subtitle">
            A focused toolkit spanning programming fundamentals, data science libraries, and modern tooling.
          </p>
        </div>

        <div className="skills-grid">
          {skillCategories.map((cat, index) => (
            <div className={`skill-card cat-${cat.accent}`} key={index}>
              <div className="skill-card-top">
                <div className="skill-cat-icon">
                  {cat.icon}
                </div>

                <div className="skill-cat-info">
                  <h3>{cat.title}</h3>
                  <span className="skill-count">
                    {cat.skills.length} competencies
                  </span>
                </div>
              </div>

              <p className="skill-cat-desc">{cat.description}</p>

              <div className="skill-pill-container">
                {cat.skills.map((skill, sIdx) => (
                  <div className="skill-pill" key={sIdx}>
                    <span className="pill-dot"></span>
                    <span className="pill-text">{skill}</span>
                  </div>
                ))}
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}

export default Skills;