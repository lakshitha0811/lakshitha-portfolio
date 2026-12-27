
import "./Resume.css";
import {
  FileText,
  Download,
  ExternalLink,
  CheckCircle,
  Sparkles
} from "lucide-react";

function Resume() {
  const resumeUrl = `${import.meta.env.BASE_URL}resume/Lakshitha-Resume.pdf`;

  const keyPoints = [
    "BE – Computer Science & Engineering (Data Science) • CGPA: 9.83",
    "SJB Institute of Technology, Bengaluru (Expected 2028)",
    "NPTEL Elite Top 5% in Data Analytics with Python (87%)",
    "Projects in AI Intrusion Detection, NLP Resume Analyzer & ML Classifiers"
  ];

  return (
    <section id="resume" className="resume-section">
      <div className="resume-container">
        <div className="section-heading">
          <span className="section-tag">
            <Sparkles size={14} /> CURRICULUM VITAE
          </span>

          <h2>
            My <span>Resume</span>
          </h2>

          <p className="section-subtitle">
            A comprehensive overview of my academic background, technical proficiencies, and project experience.
          </p>
        </div>

        <div className="resume-card">
          <div className="resume-badge-icon">
            <FileText size={36} />
          </div>

          <div className="resume-details">
            <h3>Lakshitha C. – Data Science Resume</h3>

            <p className="resume-summary">
              Interested in internship opportunities and collaborative technical projects in Data Science, Machine Learning, and Software Development.
            </p>

            <div className="resume-points-grid">
              {keyPoints.map((point, idx) => (
                <div className="resume-point" key={idx}>
                  <CheckCircle size={15} className="point-icon" />
                  <span>{point}</span>
                </div>
              ))}
            </div>

            <div className="resume-actions">
              <a
                href={resumeUrl}
                target="_blank"
                rel="noopener noreferrer"
                className="resume-btn primary-resume-btn"
                aria-label="View Lakshitha's Resume PDF in new tab"
              >
                <ExternalLink size={18} />
                <span>View Resume</span>
              </a>

              <a
                href={resumeUrl}
                download="Lakshitha-Resume.pdf"
                className="resume-btn secondary-resume-btn"
                aria-label="Download Lakshitha's Resume PDF"
              >
                <Download size={18} />
                <span>Download PDF</span>
              </a>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

export default Resume;
