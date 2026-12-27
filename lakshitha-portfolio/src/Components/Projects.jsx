import "./Projects.css";
import {
  ShieldCheck,
  FileSearch,
  Music,
  Bot,
  Newspaper,
  Layers
} from "lucide-react";

function Projects() {
  const projects = [
    {
      title: "AI Network Intrusion Detection System",
      category: "Cybersecurity & ML",
      description:
        "A machine learning-based cybersecurity system that analyzes network traffic and detects suspicious or malicious activity.",
      technologies: [
        "Python",
        "Machine Learning",
        "Scikit-learn",
        "Pandas",
        "Network Security"
      ],
      icon: <ShieldCheck size={26} />,
      accentColor: "cyan"
    },
    {
      title: "Smart Resume Analyzer",
      category: "NLP & Recruitment Tech",
      description:
        "An intelligent resume analysis tool that extracts important information, evaluates resume content, and provides useful feedback.",
      technologies: [
        "Python",
        "NLP",
        "Machine Learning",
        "Streamlit"
      ],
      icon: <FileSearch size={26} />,
      accentColor: "purple"
    },
    {
      title: "Mood-Based Music Player",
      category: "Affective Computing & ML",
      description:
        "A personalized music application that recommends or plays music based on the user's detected mood.",
      technologies: [
        "Python",
        "Emotion Detection",
        "Machine Learning",
        "Streamlit"
      ],
      icon: <Music size={26} />,
      accentColor: "teal"
    },
    {
      title: "Rapid Vehicle Service Assistant",
      category: "Conversational AI & Diagnostic",
      description:
        "A smart assistant designed to help users identify vehicle-service needs and receive quick maintenance guidance.",
      technologies: [
        "Python",
        "AI",
        "Chatbot",
        "Streamlit"
      ],
      icon: <Bot size={26} />,
      accentColor: "blue"
    },
    {
      title: "News Article Classifier",
      category: "Text Analytics & NLP",
      description:
        "An NLP project that automatically classifies news articles into relevant categories.",
      technologies: [
        "Python",
        "NLP",
        "Text Classification",
        "Scikit-learn"
      ],
      icon: <Newspaper size={26} />,
      accentColor: "cyan"
    }
  ];

  return (
    <section id="projects" className="projects-section">
      <div className="projects-container">
        <div className="section-heading">
          <span className="section-tag">
            <Layers size={14} /> WHAT I'VE BUILT
          </span>

          <h2>
            Featured <span>Projects</span>
          </h2>

          <p className="section-subtitle">
            Hands-on machine learning, NLP, and intelligent software systems built with modern engineering practices.
          </p>
        </div>

        <div className="projects-grid">
          {projects.map((project, index) => (
            <div
              className={`project-card accent-${project.accentColor}`}
              key={index}
            >
              <div className="project-card-header">
                <div className="project-icon-box">
                  {project.icon}
                </div>

                <span className="project-category-tag">
                  {project.category}
                </span>
              </div>

              <div className="project-card-body">
                <h3>{project.title}</h3>
                <p className="project-desc">
                  {project.description}
                </p>
              </div>

              <div className="project-card-footer">
                <div className="tech-tags-wrapper">
                  {project.technologies.map((tech, tIdx) => (
                    <span className="tech-tag" key={tIdx}>
                      {tech}
                    </span>
                  ))}
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}

export default Projects;