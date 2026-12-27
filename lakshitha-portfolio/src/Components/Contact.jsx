
import { useState } from "react";
import {
  Mail,
  Send,
  User,
  MessageSquare,
  MapPin,
  CheckCircle2,
  AlertCircle,
  Copy,
  Check
} from "lucide-react";
import { GithubIcon, LinkedinIcon } from "./BrandIcons";
import "./Contact.css";

function Contact() {
  const [formData, setFormData] = useState({
    name: "",
    email: "",
    message: ""
  });

  const [errors, setErrors] = useState({});
  const [submitted, setSubmitted] = useState(false);
  const [copied, setCopied] = useState(false);

  const recipientEmail = "lakshithachinnaswamy2005@gmail.com";

  const handleCopyEmail = () => {
    navigator.clipboard.writeText(recipientEmail);
    setCopied(true);
    setTimeout(() => setCopied(false), 2500);
  };

  const validate = () => {
    const errs = {};

    if (!formData.name.trim() || formData.name.trim().length < 2) {
      errs.name = "Please enter your name (at least 2 characters).";
    }

    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    if (!formData.email.trim() || !emailRegex.test(formData.email.trim())) {
      errs.email = "Please enter a valid email address.";
    }

    if (!formData.message.trim() || formData.message.trim().length < 10) {
      errs.message = "Please enter a message (at least 10 characters).";
    }

    return errs;
  };

  const handleChange = (e) => {
    const { name, value } = e.target;

    setFormData((prev) => ({ ...prev, [name]: value }));

    if (errors[name]) {
      setErrors((prev) => ({ ...prev, [name]: "" }));
    }
  };

  const handleSubmit = (e) => {
    e.preventDefault();

    const validationErrors = validate();

    if (Object.keys(validationErrors).length > 0) {
      setErrors(validationErrors);
      return;
    }

    setSubmitted(true);

    const subject = encodeURIComponent(
      `Portfolio Inquiry from ${formData.name.trim()}`
    );

    const body = encodeURIComponent(
      `Hello Lakshitha,\n\nName: ${formData.name.trim()}\nEmail: ${formData.email.trim()}\n\nMessage:\n${formData.message.trim()}\n\n--\nSent from Portfolio Website`
    );

    // Direct mailto fallback
    setTimeout(() => {
      window.location.href = `mailto:${recipientEmail}?subject=${subject}&body=${body}`;
    }, 600);
  };

  return (
    <section className="contact-section" id="contact">
      <div className="contact-container">
        <div className="section-heading">
          <span className="section-tag">
            <Mail size={14} /> GET IN TOUCH
          </span>

          <h2>
            Contact <span>Me</span>
          </h2>

          <p className="section-subtitle">
            Open for internships, data science collaborations, and discussions
            on intelligent technology.
          </p>
        </div>

        <div className="contact-layout">
          {/* Info Side */}
          <div className="contact-info-panel">
            <div className="contact-info-header">
              <h3>Let's build something intelligent together.</h3>

              <p>
                Whether you have an internship opportunity, a project to
                collaborate on, or just want to discuss machine learning and
                data science, my inbox is always open.
              </p>
            </div>

            <div className="contact-links-list">
              <div className="contact-channel-card email-channel">
                <div className="channel-icon">
                  <Mail size={20} />
                </div>

                <div className="channel-details">
                  <span className="channel-label">Email Address</span>

                  <a
                    href={`mailto:${recipientEmail}`}
                    className="channel-value"
                  >
                    {recipientEmail}
                  </a>
                </div>

                <button
                  type="button"
                  className="copy-btn"
                  onClick={handleCopyEmail}
                  title="Copy email to clipboard"
                  aria-label="Copy email address"
                >
                  {copied ? <Check size={16} /> : <Copy size={16} />}
                </button>
              </div>

              <a
                href="https://www.linkedin.com/in/lakshitha-c-386471330"
                target="_blank"
                rel="noopener noreferrer"
                className="contact-channel-card"
                aria-label="Visit Lakshitha's LinkedIn Profile"
              >
                <div className="channel-icon linkedin-icon">
                  <LinkedinIcon size={20} />
                </div>

                <div className="channel-details">
                  <span className="channel-label">LinkedIn</span>
                  <span className="channel-value">
                    linkedin.com/in/lakshitha-c-386471330
                  </span>
                </div>
              </a>

              <a
                href="https://github.com/lakshitha0811"
                target="_blank"
                rel="noopener noreferrer"
                className="contact-channel-card"
                aria-label="Visit Lakshitha's GitHub Profile"
              >
                <div className="channel-icon github-icon">
                  <GithubIcon size={20} />
                </div>

                <div className="channel-details">
                  <span className="channel-label">GitHub</span>
                  <span className="channel-value">
                    github.com/lakshitha0811
                  </span>
                </div>
              </a>

              <div className="contact-channel-card location-channel">
                <div className="channel-icon location-icon">
                  <MapPin size={20} />
                </div>

                <div className="channel-details">
                  <span className="channel-label">Location</span>
                  <span className="channel-value">
                    Bengaluru, Karnataka, India
                  </span>
                </div>
              </div>
            </div>
          </div>

          {/* Form Side */}
          <div className="contact-card">
            <h3>Send a Message</h3>

            <p className="form-subtext">
              Fill out the form below and click submit to open your preferred
              mail client.
            </p>

            {submitted && (
              <div className="form-success-banner" role="alert">
                <CheckCircle2 size={18} />
                <span>
                  Thank you! Preparing your email client with your message...
                </span>
              </div>
            )}

            <form
              className="contact-form"
              onSubmit={handleSubmit}
              noValidate
            >
              <div className="form-group">
                <label htmlFor="contact-name">
                  Full Name <span className="required-star">*</span>
                </label>

                <div
                  className={`input-wrapper ${
                    errors.name ? "has-error" : ""
                  }`}
                >
                  <User size={18} className="input-icon" />

                  <input
                    type="text"
                    id="contact-name"
                    name="name"
                    placeholder="e.g. Alex Johnson"
                    value={formData.name}
                    onChange={handleChange}
                    aria-required="true"
                    aria-invalid={!!errors.name}
                    aria-describedby={
                      errors.name ? "name-error" : undefined
                    }
                  />
                </div>

                {errors.name && (
                  <span id="name-error" className="field-error">
                    <AlertCircle size={13} /> {errors.name}
                  </span>
                )}
              </div>

              <div className="form-group">
                <label htmlFor="contact-email">
                  Email Address <span className="required-star">*</span>
                </label>

                <div
                  className={`input-wrapper ${
                    errors.email ? "has-error" : ""
                  }`}
                >
                  <Mail size={18} className="input-icon" />

                  <input
                    type="email"
                    id="contact-email"
                    name="email"
                    placeholder="e.g. alex@example.com"
                    value={formData.email}
                    onChange={handleChange}
                    aria-required="true"
                    aria-invalid={!!errors.email}
                    aria-describedby={
                      errors.email ? "email-error" : undefined
                    }
                  />
                </div>

                {errors.email && (
                  <span id="email-error" className="field-error">
                    <AlertCircle size={13} /> {errors.email}
                  </span>
                )}
              </div>

              <div className="form-group">
                <label htmlFor="contact-message">
                  Your Message <span className="required-star">*</span>
                </label>

                <div
                  className={`input-wrapper textarea-wrapper ${
                    errors.message ? "has-error" : ""
                  }`}
                >
                  <MessageSquare
                    size={18}
                    className="input-icon textarea-icon"
                  />

                  <textarea
                    id="contact-message"
                    name="message"
                    rows="5"
                    placeholder="Hello Lakshitha, I'd like to discuss an opportunity..."
                    value={formData.message}
                    onChange={handleChange}
                    aria-required="true"
                    aria-invalid={!!errors.message}
                    aria-describedby={
                      errors.message ? "message-error" : undefined
                    }
                  />
                </div>

                {errors.message && (
                  <span id="message-error" className="field-error">
                    <AlertCircle size={13} /> {errors.message}
                  </span>
                )}
              </div>

              <button type="submit" className="contact-submit-btn">
                <span>Send Message</span>
                <Send size={16} />
              </button>
            </form>
          </div>
        </div>
      </div>
    </section>
  );
}

export default Contact;
