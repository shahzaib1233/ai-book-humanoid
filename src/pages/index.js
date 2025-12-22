import React, { useState } from 'react';
import clsx from 'clsx';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Layout from '@theme/Layout';
import Heading from '@theme/Heading';

import styles from './index.module.css';

// Icons for features section
const FeatureIcon = ({ icon, className = '' }) => (
  <div className={`${styles.featureIcon} ${className}`}>
    {icon}
  </div>
);

// Feature grid component
const FeatureGrid = () => {
  const features = [
    {
      title: 'Physical AI & Embodied Intelligence',
      icon: (
        <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
          <path d="M12 8c2.76 0 5 2.24 5 5s-2.24 5-5 5-5-2.24-5-5 2.24-5 5-5z"/>
          <path d="M12 3v1m0 16v1M5 12h1m12 0h1M8.08 8.08l.7.7m10.14 10.14l.7.7M16 4l-4 4-4-4m4 12l-4-4 4-4"/>
        </svg>
      ),
      description: 'Learn about the convergence of artificial intelligence with physical systems, focusing on embodied intelligence in humanoid robots.'
    },
    {
      title: 'Four Core Technologies',
      icon: (
        <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
          <rect x="3" y="3" width="18" height="18" rx="2" ry="2"/>
          <line x1="3" y1="9" x2="21" y2="9"/>
          <line x1="9" y1="21" x2="9" y2="9"/>
        </svg>
      ),
      description: 'Master ROS 2, Gazebo, NVIDIA Isaac, and Vision-Language-Action systems that form the foundation of modern robotics.'
    },
    {
      title: 'Interactive Learning',
      icon: (
        <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
          <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>
        </svg>
      ),
      description: 'Engage with our AI-powered chatbot assistant and personalized content that adapts to your technical background.'
    },
    {
      title: 'Simulation & Testing',
      icon: (
        <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
          <polygon points="12 2 2 7 12 12 22 7 12 2"/>
          <polyline points="2 17 12 22 22 17"/>
          <polyline points="2 12 12 17 22 12"/>
        </svg>
      ),
      description: 'Practice with realistic simulation environments before deploying to real hardware.'
    },
    {
      title: 'RAG & Citations',
      icon: (
        <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
          <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
          <polyline points="14 2 14 8 20 8"/>
          <line x1="16" y1="13" x2="8" y2="13"/>
          <line x1="16" y1="17" x2="8" y2="17"/>
          <polyline points="10 9 9 9 8 9"/>
        </svg>
      ),
      description: 'Access to verified knowledge with proper citations and references for academic rigor.'
    },
    {
      title: 'AI Assistant',
      icon: (
        <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
          <circle cx="12" cy="12" r="10"/>
          <path d="M8 12h8"/>
          <path d="M12 8h.01"/>
        </svg>
      ),
      description: '24/7 AI assistant with deep knowledge of robotics concepts and troubleshooting.'
    }
  ];

  return (
    <section className={styles.featureGridSection}>
      <div className="container">
        <div className="row">
          <div className="col col--12">
            <div className={styles.sectionHeader}>
              <Heading as="h2" className={styles.sectionTitle}>
                Everything You Need to Master
                <span className={styles.gradientText}> Humanoid Robotics</span>
              </Heading>
              <p className={styles.sectionSubtitle}>
                Comprehensive learning modules designed for students, researchers, and builders
              </p>
            </div>
          </div>
        </div>
        <div className={`${styles.featureGrid} ${styles.grid}`}>
          {features.map((feature, index) => (
            <div key={index} className={`${styles.featureCard} ${styles.card}`}>
              <FeatureIcon icon={feature.icon} />
              <h3 className={styles.featureTitle}>{feature.title}</h3>
              <p className={styles.featureDescription}>{feature.description}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
};

// Learning Path Component
const LearningPath = () => {
  const steps = [
    {
      title: 'Foundation',
      description: 'Start with basic concepts and theory',
      duration: '2 weeks'
    },
    {
      title: 'Simulation',
      description: 'Practice in virtual environments',
      duration: '3 weeks'
    },
    {
      title: 'Integration',
      description: 'Combine technologies and build projects',
      duration: '4 weeks'
    },
    {
      title: 'Deployment',
      description: 'Deploy to real hardware',
      duration: '2 weeks'
    }
  ];

  return (
    <section className={styles.learningPathSection}>
      <div className="container">
        <div className="row">
          <div className="col col--12">
            <div className={styles.sectionHeader}>
              <Heading as="h2" className={styles.sectionTitle}>
                Structured <span className={styles.gradientText}>Learning Path</span>
              </Heading>
              <p className={styles.sectionSubtitle}>
                A clear roadmap to guide you from beginner to expert
              </p>
            </div>
          </div>
        </div>
        <div className={styles.learningPath}>
          {steps.map((step, index) => (
            <div key={index} className={styles.learningStep}>
              <div className={styles.stepNumber}>0{index + 1}</div>
              <div className={styles.stepContent}>
                <h3 className={styles.stepTitle}>{step.title}</h3>
                <p className={styles.stepDescription}>{step.description}</p>
                <span className={styles.stepDuration}>{step.duration}</span>
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
};

// Testimonials Component
const Testimonials = () => {
  const testimonials = [
    {
      name: 'Sarah Chen',
      role: 'PhD Robotics Researcher',
      content: 'This platform helped me understand the integration between AI and physical systems in ways traditional textbooks couldn\'t.',
      avatar: 'SC'
    },
    {
      name: 'Marcus Rodriguez',
      role: 'Robotics Engineer',
      content: 'The hands-on approach with real simulations made learning robotics concepts much more intuitive and practical.',
      avatar: 'MR'
    },
    {
      name: 'Dr. Aisha Patel',
      role: 'Professor of AI',
      content: 'Finally, a resource that bridges the gap between theoretical knowledge and practical implementation in robotics.',
      avatar: 'AP'
    },
    {
      name: 'James Wilson',
      role: 'AI Startup Founder',
      content: 'The RAG system with proper citations made this my go-to reference for cutting-edge robotics research.',
      avatar: 'JW'
    }
  ];

  return (
    <section className={styles.testimonialsSection}>
      <div className="container">
        <div className="row">
          <div className="col col--12">
            <div className={styles.sectionHeader}>
              <Heading as="h2" className={styles.sectionTitle}>
                Trusted by <span className={styles.gradientText}>Researchers & Builders</span>
              </Heading>
              <p className={styles.sectionSubtitle}>
                Join thousands of professionals advancing robotics knowledge
              </p>
            </div>
          </div>
        </div>
        <div className={styles.testimonialsGrid}>
          {testimonials.map((testimonial, index) => (
            <div key={index} className={`${styles.testimonialCard} ${styles.card}`}>
              <div className={styles.testimonialAvatar}>
                {testimonial.avatar}
              </div>
              <p className={styles.testimonialContent}>"{testimonial.content}"</p>
              <div className={styles.testimonialAuthor}>
                <strong>{testimonial.name}</strong>
                <span>{testimonial.role}</span>
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
};

// FAQ Component
const FAQ = () => {
  const [openIndex, setOpenIndex] = useState(null);

  const faqs = [
    {
      question: 'Do I need prior robotics experience?',
      answer: 'No, the platform is designed for all levels. We start with foundational concepts and gradually build up to advanced topics.'
    },
    {
      question: 'What hardware do I need?',
      answer: 'You can start with just a computer for simulations. We provide recommendations for hardware as you progress to real-world applications.'
    },
    {
      question: 'Is there a community aspect?',
      answer: 'Yes, we have active forums, study groups, and regular virtual meetups for learners at all levels.'
    },
    {
      question: 'How often is content updated?',
      answer: 'Our content is updated monthly with the latest research and industry developments in robotics.'
    }
  ];

  const toggleFAQ = (index) => {
    setOpenIndex(openIndex === index ? null : index);
  };

  return (
    <section className={styles.faqSection}>
      <div className="container">
        <div className="row">
          <div className="col col--12">
            <div className={styles.sectionHeader}>
              <Heading as="h2" className={styles.sectionTitle}>
                Frequently <span className={styles.gradientText}>Asked Questions</span>
              </Heading>
              <p className={styles.sectionSubtitle}>
                Everything you need to know about the platform
              </p>
            </div>
          </div>
        </div>
        <div className={styles.faqContainer}>
          {faqs.map((faq, index) => (
            <div key={index} className={styles.faqItem}>
              <button
                className={styles.faqQuestion}
                onClick={() => toggleFAQ(index)}
                aria-expanded={openIndex === index}
              >
                {faq.question}
                <span className={`${styles.faqIcon} ${openIndex === index ? styles.faqIconOpen : ''}`}>
                  <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                    <path d="M6 9l6 6 6-6"/>
                  </svg>
                </span>
              </button>
              <div
                className={`${styles.faqAnswer} ${openIndex === index ? styles.faqAnswerOpen : ''}`}
                style={{
                  maxHeight: openIndex === index ? '200px' : '0',
                  opacity: openIndex === index ? '1' : '0'
                }}
              >
                <p>{faq.answer}</p>
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
};

// Use Cases Component
const UseCases = () => {
  const useCases = [
    {
      title: 'Students',
      description: 'Accelerate your learning with interactive content and AI assistance',
      icon: (
        <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
          <path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1 0-5H20"/>
        </svg>
      )
    },
    {
      title: 'Researchers',
      description: 'Access cutting-edge research with proper citations and verification',
      icon: (
        <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
          <path d="M12 2L2 7l10 5 10-5-10-5z"/>
          <path d="M2 17l10 5 10-5"/>
          <path d="M2 12l10 5 10-5"/>
        </svg>
      )
    },
    {
      title: 'Builders',
      description: 'Practical implementation guides and hardware integration support',
      icon: (
        <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
          <circle cx="12" cy="12" r="10"/>
          <path d="M12 6v6l4 2"/>
        </svg>
      )
    }
  ];

  return (
    <section className={styles.useCasesSection}>
      <div className="container">
        <div className="row">
          <div className="col col--12">
            <div className={styles.sectionHeader}>
              <Heading as="h2" className={styles.sectionTitle}>
                For <span className={styles.gradientText}>Every Role</span>
              </Heading>
              <p className={styles.sectionSubtitle}>
                Whether you're learning, researching, or building
              </p>
            </div>
          </div>
        </div>
        <div className={styles.useCasesGrid}>
          {useCases.map((useCase, index) => (
            <div key={index} className={`${styles.useCaseCard} ${styles.card}`}>
              <div className={styles.useCaseIcon}>
                {useCase.icon}
              </div>
              <h3 className={styles.useCaseTitle}>{useCase.title}</h3>
              <p className={styles.useCaseDescription}>{useCase.description}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
};

// Final CTA Component
const FinalCTA = () => {
  return (
    <section className={styles.finalCTASection}>
      <div className="container">
        <div className="row">
          <div className="col col--12">
            <div className={styles.finalCTAContent}>
              <Heading as="h2" className={styles.finalCTATitle}>
                Ready to Start Your <span className={styles.gradientText}>Robotics Journey?</span>
              </Heading>
              <p className={styles.finalCTASubtitle}>
                Join thousands of students and researchers mastering humanoid robotics
              </p>
              <div className={styles.finalCTAButtons}>
                <Link className="button button--primary button--lg" to="/docs/intro">
                  Get Started Now
                </Link>
                <Link className="button button--secondary button--lg" to="/docs/intro">
                  Explore Modules
                </Link>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};

// Demo Preview Component
const DemoPreview = () => {
  return (
    <section className={styles.demoPreviewSection}>
      <div className="container">
        <div className="row">
          <div className="col col--12">
            <div className={styles.sectionHeader}>
              <Heading as="h2" className={styles.sectionTitle}>
                See It In <span className={styles.gradientText}>Action</span>
              </Heading>
              <p className={styles.sectionSubtitle}>
                Interactive demos and real-time AI assistance
              </p>
            </div>
          </div>
        </div>
        <div className={styles.demoContainer}>
          <div className={styles.demoFrame}>
            <div className={styles.demoContent}>
              <div className={styles.demoPlaceholder}>
                <svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                  <rect x="2" y="3" width="20" height="14" rx="2" ry="2"/>
                  <line x1="8" y1="21" x2="16" y2="21"/>
                  <line x1="12" y1="17" x2="12" y2="21"/>
                </svg>
                <p>Interactive Demo Preview</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};

// Social Proof Component
const SocialProof = () => {
  const metrics = [
    { value: '50+', label: 'Modules' },
    { value: '10K+', label: 'Learners' },
    { value: 'AI', label: 'Assistant' },
    { value: 'RAG', label: 'Citations' }
  ];

  return (
    <div className={styles.socialProofStrip}>
      <div className="container">
        <div className={styles.socialProofGrid}>
          {metrics.map((metric, index) => (
            <div key={index} className={styles.socialProofItem}>
              <strong className={styles.socialProofValue}>{metric.value}</strong>
              <span className={styles.socialProofLabel}>{metric.label}</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
};

function HomepageHeader() {
  const {siteConfig} = useDocusaurusContext();
  return (
    <header className={styles.heroSection}>
      <div className={styles.heroBackground}>
        <div className={styles.backgroundBlob1}></div>
        <div className={styles.backgroundBlob2}></div>
        <div className={styles.backgroundBlob3}></div>
        <div className={styles.backgroundNoise}></div>
      </div>
      <div className="container">
        <div className="row">
          <div className="col col--12">
            <div className={styles.heroContent}>
              <div className={styles.heroBadge}>
                <span className={styles.badgeText}>🤖 AI-Powered Learning Platform</span>
              </div>
              <h1 className={styles.heroTitle}>
                {siteConfig.title}
              </h1>
              <p className={styles.heroSubtitle}>
                {siteConfig.tagline}
              </p>
              <div className={styles.heroButtons}>
                <Link className="button button--primary button--lg" to="/docs/intro">
                  Start Learning - 5min ⏱️
                </Link>
                <Link className="button button--secondary button--lg" to="/docs/intro">
                  Explore Content
                </Link>
              </div>
              <div className={styles.heroStats}>
                <div className={styles.statItem}>
                  <span className={styles.statNumber}>50+</span>
                  <span className={styles.statLabel}>Learning Modules</span>
                </div>
                <div className={styles.statItem}>
                  <span className={styles.statNumber}>10K+</span>
                  <span className={styles.statLabel}>Active Learners</span>
                </div>
                <div className={styles.statItem}>
                  <span className={styles.statNumber}>24/7</span>
                  <span className={styles.statLabel}>AI Assistance</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </header>
  );
}

// Closing Section Component
const ClosingSection = () => {
  return (
    <section className={styles.closingSection}>
      <div className="container">
        <div className="row">
          <div className="col col--12">
            <div className={styles.closingContent}>
              <div className={styles.closingIcon}>
                <svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
                  <path d="M4 11a9 9 0 0 1 9 9"/>
                  <path d="M4 4a16 16 0 0 1 16 16"/>
                  <circle cx="5" cy="10" r="1"/>
                </svg>
              </div>
              <h2 className={styles.closingTitle}>
                Ready to <span className={styles.gradientText}>Transform</span> Your Robotics Journey?
              </h2>
              <p className={styles.closingSubtitle}>
                Join thousands of learners who are already mastering humanoid robotics with our AI-powered platform
              </p>
              <div className={styles.closingStats}>
                <div className={styles.closingStat}>
                  <span className={styles.statValue}>50+</span>
                  <span className={styles.statLabel}>Modules</span>
                </div>
                <div className={styles.closingStat}>
                  <span className={styles.statValue}>10K+</span>
                  <span className={styles.statLabel}>Learners</span>
                </div>
                <div className={styles.closingStat}>
                  <span className={styles.statValue}>24/7</span>
                  <span className={styles.statLabel}>AI Support</span>
                </div>
              </div>
              <div className={styles.closingButtons}>
                <Link className="button button--primary button--lg" to="/docs/intro">
                  Start Learning Now
                </Link>
                <Link className="button button--secondary button--lg" to="/docs/intro">
                  Explore Features
                </Link>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};

export default function Home() {
  const {siteConfig} = useDocusaurusContext();
  return (
    <Layout
      title={`Hello from ${siteConfig.title}`}
      description="Teaching Physical AI and Humanoid Robotics">
      <HomepageHeader />
      <main>
        <SocialProof />
        <FeatureGrid />
        <LearningPath />
        <DemoPreview />
        <UseCases />
        <Testimonials />
        <FAQ />
        <FinalCTA />
        <ClosingSection />
      </main>
    </Layout>
  );
}