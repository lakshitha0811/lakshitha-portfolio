import "./Education.css";
import {
  GraduationCap,
  School,
  BookOpen,
  Calendar,
  MapPin,
  Award
} from "lucide-react";

function Education() {
  const educationData = [
    {
      degree: "Bachelor of Engineering (BE)",
      branch: "Computer Science and Engineering (Data Science)",
      institution: "SJB Institute of Technology",
      location: "Bengaluru, Karnataka, India",
      timeline: "2024 – 2028",
      scoreBadge: "CGPA: 9.83",
      status: "Currently Pursuing (Expected Graduation: 2028)",
      highlights: [
        "Specializing in Data Science, Machine Learning algorithms, and intelligent systems",
        "Rigorous coursework in Data Structures, Algorithms, Python, DBMS, and Mathematics",
        "Consistent academic excellence with a current cumulative CGPA of 9.83"
      ],
      icon: <GraduationCap size={26} />,
      isCurrent: true
    },
    {
      degree: "Pre-University Course (12th Grade / PUC)",
      branch: "Science Stream (PCMB)",
      institution: "Govt SHVNM Girls PU College",
      location: "Karnataka, India",
      timeline: "2022 – 2024",
      scoreBadge: "Aggregate: 94.16%",
      status: "Completed with Distinction",
      highlights: [
        "Strong foundation in Mathematics, Physics, Chemistry, and Biology",
        "Distinction achievement reflecting analytical discipline and consistency"
      ],
      icon: <School size={24} />,
      isCurrent: false
    },
    {
      degree: "Secondary School Leaving Certificate (10th Grade / SSLC)",
      branch: "General High School Education",
      institution: "St. Mary's Girls High School",
      location: "Karnataka, India",
      timeline: "Completed",
      scoreBadge: "Score: 90.56%",
      status: "Completed with Distinction",
      highlights: [
        "Excellence across Mathematics, Science, and Social Sciences",
        "Active participation in science exhibitions and school co-curricular activities"
      ],
      icon: <BookOpen size={24} />,
      isCurrent: false
    }
  ];

  return (
    <section id="education" className="education-section">
      <div className="education-container">
        <div className="section-heading">
          <span className="section-tag">
            <Award size={14} /> MY ACADEMIC JOURNEY
          </span>

          <h2>
            My <span>Education</span>
          </h2>

          <p className="section-subtitle">
            Strong academic foundations driving analytical rigor and technical competence.
          </p>
        </div>

        <div className="education-timeline">
          {educationData.map((item, index) => (
            <div
              className={`education-card ${item.isCurrent ? "current-card" : ""}`}
              key={index}
            >
              <div className="education-header">
                <div className="education-icon-wrap">
                  {item.icon}
                </div>

                <div className="education-main-info">
                  <div className="education-meta-top">
                    <span className="education-timeline-pill">
                      <Calendar size={13} /> {item.timeline}
                    </span>

                    <span className="education-score-pill">
                      {item.scoreBadge}
                    </span>
                  </div>

                  <h3>{item.degree}</h3>
                  <h4>{item.branch}</h4>

                  <div className="education-institution-row">
                    <span className="institution-name">
                      {item.institution}
                    </span>

                    <span className="institution-separator">•</span>

                    <span className="institution-loc">
                      <MapPin size={13} /> {item.location}
                    </span>
                  </div>
                </div>
              </div>

              <div className="education-body">
                <div className="education-status-badge">
                  <span className="status-dot"></span>
                  {item.status}
                </div>

                <ul className="education-highlights-list">
                  {item.highlights.map((point, pIdx) => (
                    <li key={pIdx}>{point}</li>
                  ))}
                </ul>
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}

export default Education;