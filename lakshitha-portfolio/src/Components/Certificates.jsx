
import "./Certificates.css";
import { Award, Cloud, CheckCircle2, ShieldCheck } from "lucide-react";

function Certificates() {
  const certifications = [
    {
      title: "NPTEL – Data Analytics with Python",
      issuer: "NPTEL (Funded by MoE, Govt. of India / IIT Roorkee & Swayam)",
      badges: ["Consolidated Score: 87%", "Elite", "Top 5%"],
      description:
        "Comprehensive 12-week course covering data manipulation, statistical analysis, exploratory modeling, and predictive analytics using Python.",
      icon: <Award size={26} />,
      accent: "cyan",
      score: "87%"
    },
    {
      title: "NPTEL – Introduction to Internet of Things",
      issuer: "NPTEL (Funded by MoE, Govt. of India / IIT Kharagpur & Swayam)",
      badges: ["Consolidated Score: 79%", "Elite"],
      description:
        "Comprehensive 12-week certification in IoT architectures, sensor networks, connectivity protocols, and cloud integration.",
      icon: <Award size={26} />,
      accent: "teal",
      score: "79%"
    },
    {
      title: "Google Cloud / GDG Certification",
      issuer: "Google Cloud / Google Developer Groups (GDG)",
      badges: ["Verified Credential"],
      description:
        "Cloud technologies, foundational architectures, and developer community technical learning initiatives.",
      icon: <Cloud size={26} />,
      accent: "purple",
      score: null
    }
  ];

  return (
    <section id="certifications" className="certificates-section">
      <div className="certificates-container">
        <div className="section-heading">
          <span className="section-tag">
            <ShieldCheck size={14} /> VERIFIED CREDENTIALS
          </span>

          <h2>
            My <span>Certifications</span>
          </h2>

          <p className="section-subtitle">
            Rigorous national and industry-recognized certifications validating technical competence.
          </p>
        </div>

        <div className="certificates-grid">
          {certifications.map((cert, index) => (
            <div
              className={`certificate-card cert-${cert.accent}`}
              key={index}
            >
              <div className="cert-header">
                <div className="cert-icon-wrapper">
                  {cert.icon}
                </div>

                {cert.score && (
                  <div className="cert-score-badge">
                    <span>Score</span>
                    <strong>{cert.score}</strong>
                  </div>
                )}
              </div>

              <div className="cert-body">
                <h3>{cert.title}</h3>
                <p className="cert-issuer">{cert.issuer}</p>
                <p className="cert-desc">{cert.description}</p>
              </div>

              <div className="cert-footer">
                <div className="cert-badges-list">
                  {cert.badges.map((b, bIdx) => (
                    <span className="cert-pill" key={bIdx}>
                      <CheckCircle2 size={12} /> {b}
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

export default Certificates;
