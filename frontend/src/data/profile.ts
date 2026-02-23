import { Project, Skill, Experience, SocialLink } from '../types';
import profileImg from '../assets/images/profile.png';
export const personalInfo = {
  name: "John Doe",
  title: "Full Stack Developer & AI Enthusiast",
  email: "john.doe@example.com",
  phone: "+1 (555) 123-4567",
  location: "San Francisco, CA",
  github: "https://github.com/johndoe",
  linkedin: "https://linkedin.com/in/johndoe",
  twitter: "https://twitter.com/johndoe",
  bio: "Passionate full-stack developer with 3+ years of experience building web applications. Love integrating AI capabilities into practical solutions. Currently focused on React, TypeScript, and Python.",
  profileImage: profileImg
  
};

export const skills: Skill[] = [
  { name: "React", icon: "⚛️", level: 90, category: "frontend" },
  { name: "TypeScript", icon: "📘", level: 85, category: "frontend" },
  { name: "Python", icon: "🐍", level: 88, category: "backend" },
  { name: "FastAPI", icon: "⚡", level: 82, category: "backend" },
  { name: "Node.js", icon: "🟢", level: 80, category: "backend" },
  { name: "Tailwind CSS", icon: "🎨", level: 95, category: "frontend" },
  { name: "MongoDB", icon: "🍃", level: 75, category: "database" },
  { name: "PostgreSQL", icon: "🐘", level: 70, category: "database" },
  { name: "Docker", icon: "🐳", level: 65, category: "tools" },
  { name: "Git", icon: "📦", level: 85, category: "tools" },
  { name: "AWS", icon: "☁️", level: 60, category: "tools" },
  { name: "AI/ML", icon: "🤖", level: 70, category: "backend" },
];

export const experiences: Experience[] = [
  {
    company: "Tech Corp",
    position: "Software Engineer Intern",
    startDate: "June 2024",
    endDate: "Present",
    description: [
      "Developed full-stack features using React, TypeScript, and FastAPI",
      "Implemented real-time chat functionality with WebSocket",
      "Optimized database queries reducing response time by 40%"
    ]
  },
  {
    company: "University of Technology",
    position: "Teaching Assistant",
    startDate: "Sept 2023",
    endDate: "May 2024",
    description: [
      "Assisted students in web development concepts",
      "Conducted weekly coding workshops",
      "Graded assignments and provided feedback"
    ]
  }
];

export const projects: Project[] = [
  {
    id: 1,
    title: "AI Resume Chat Portfolio",
    description: "Interactive portfolio with AI-powered chat that answers questions about my resume using OpenRouter API. Features real-time responses and chat history.",
    image: "https://images.unsplash.com/photo-1555066931-4365d14bab8c?w=800",
    technologies: ["React", "TypeScript", "FastAPI", "AI", "Tailwind"],
    github: "https://github.com/johndoe/portfolio-ai",
    live: "https://portfolio-ai.vercel.app"
  },
  {
    id: 2,
    title: "E-Commerce Platform",
    description: "Full-stack e-commerce platform with real-time inventory, Stripe payment integration, and admin dashboard for managing products and orders.",
    image: "https://images.unsplash.com/photo-1557821552-17105176677c?w=800",
    technologies: ["Next.js", "Node.js", "MongoDB", "Stripe", "Tailwind"],
    github: "https://github.com/johndoe/ecommerce",
    live: "https://ecommerce-demo.vercel.app"
  },
  {
    id: 3,
    title: "Task Management App",
    description: "Collaborative task management tool with real-time updates, drag-and-drop interface, team workspaces, and progress tracking.",
    image: "https://images.unsplash.com/photo-1540350394557-8d14678e7f91?w=800",
    technologies: ["React", "TypeScript", "Express", "Socket.io", "PostgreSQL"],
    github: "https://github.com/johndoe/taskmaster",
    live: "https://taskmaster.vercel.app"
  },
  {
    id: 4,
    title: "Weather Dashboard",
    description: "Weather application with interactive maps, 7-day forecasts, and location-based recommendations using OpenWeatherMap API.",
    image: "https://images.unsplash.com/photo-1592210454359-9043f067919b?w=800",
    technologies: ["React", "Chart.js", "API Integration", "CSS Modules"],
    github: "https://github.com/johndoe/weather-app",
    live: "https://weather-dashboard.vercel.app"
  }
];

export const socialLinks: SocialLink[] = [
  { name: "GitHub", url: "https://github.com/johndoe", icon: "github" },
  { name: "LinkedIn", url: "https://linkedin.com/in/johndoe", icon: "linkedin" },
  { name: "Twitter", url: "https://twitter.com/johndoe", icon: "twitter" },
];