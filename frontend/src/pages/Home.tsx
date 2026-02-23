import React from 'react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { ArrowRight, Code, Brain, Sparkles, Github, Linkedin, Twitter, Mail } from 'lucide-react';
import { personalInfo, skills } from '../data/profile';

const Home: React.FC = () => {
  const featuredSkills = skills.slice(0, 6);

  return (
    <div className="container-custom py-12">
      {/* Hero Section */}
      <div className="flex flex-col lg:flex-row items-center justify-between gap-12">
        <motion.div
          initial={{ opacity: 0, x: -50 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ duration: 0.5 }}
          className="flex-1"
        >
          <h1 className="text-5xl md:text-6xl font-bold mb-6">
            Hi, I'm{' '}
            <span className="gradient-text">{personalInfo.name}</span>
          </h1>
          <p className="text-xl text-gray-600 dark:text-gray-300 mb-4">
            {personalInfo.title}
          </p>
          <p className="text-lg text-gray-600 dark:text-gray-300 mb-8 leading-relaxed">
            {personalInfo.bio}
          </p>
          
          {/* Social Links */}
          <div className="flex space-x-4 mb-8">
            <a href={personalInfo.github} target="_blank" rel="noopener noreferrer" 
               className="p-3 bg-gray-200 dark:bg-gray-800 rounded-lg hover:bg-gray-300 dark:hover:bg-gray-700 transition">
              <Github size={24} />
            </a>
            <a href={personalInfo.linkedin} target="_blank" rel="noopener noreferrer" 
               className="p-3 bg-gray-200 dark:bg-gray-800 rounded-lg hover:bg-gray-300 dark:hover:bg-gray-700 transition">
              <Linkedin size={24} />
            </a>
            <a href={personalInfo.twitter} target="_blank" rel="noopener noreferrer" 
               className="p-3 bg-gray-200 dark:bg-gray-800 rounded-lg hover:bg-gray-300 dark:hover:bg-gray-700 transition">
              <Twitter size={24} />
            </a>
            <a href={`mailto:${personalInfo.email}`} 
               className="p-3 bg-gray-200 dark:bg-gray-800 rounded-lg hover:bg-gray-300 dark:hover:bg-gray-700 transition">
              <Mail size={24} />
            </a>
          </div>

          <div className="flex flex-wrap gap-4">
            <Link to="/projects" className="btn-primary flex items-center gap-2">
              View Projects <ArrowRight size={18} />
            </Link>
            <Link to="/chat" className="btn-secondary flex items-center gap-2">
              Try AI Chat <Brain size={18} />
            </Link>
          </div>
        </motion.div>

        <motion.div
          initial={{ opacity: 0, x: 50 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ duration: 0.5 }}
          className="flex-1"
        >
          <div className="relative">
            {/* Profile Photo - Updated with actual image */}
            <div className="w-64 h-64 md:w-80 md:h-80 mx-auto rounded-2xl overflow-hidden shadow-2xl border-4 border-white dark:border-gray-800">
              <img 
                src={personalInfo.profileImage} 
                alt={personalInfo.name}
                className="w-full h-full object-cover"
              />
            </div>
            
            {/* Decorative elements */}
            <div className="absolute -top-4 -left-4 w-20 h-20 bg-blue-500 rounded-full opacity-20 animate-pulse"></div>
            <div className="absolute -bottom-4 -right-4 w-20 h-20 bg-purple-500 rounded-full opacity-20 animate-pulse delay-700"></div>
          </div>
        </motion.div>
      </div>

      {/* Skills Preview */}
      <motion.div
        initial={{ opacity: 0, y: 50 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, delay: 0.2 }}
        className="mt-24"
      >
        <h2 className="text-3xl font-bold text-center mb-12">
          <span className="gradient-text">Featured Skills</span>
        </h2>
        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-6">
          {featuredSkills.map((skill, index) => (
            <motion.div
              key={skill.name}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.1 }}
              className="card text-center hover:shadow-xl"
            >
              <div className="text-4xl mb-3">{skill.icon}</div>
              <h3 className="font-semibold">{skill.name}</h3>
              <div className="mt-2 text-sm text-gray-600 dark:text-gray-400">
                {skill.level}%
              </div>
            </motion.div>
          ))}
        </div>
        <div className="text-center mt-8">
          <Link to="/about" className="text-blue-500 hover:text-blue-600 dark:text-blue-400 inline-flex items-center gap-2">
            View all skills <ArrowRight size={16} />
          </Link>
        </div>
      </motion.div>

      {/* CTA Section */}
      <motion.div
        initial={{ opacity: 0, y: 50 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, delay: 0.4 }}
        className="mt-24"
      >
        <div className="gradient-bg rounded-3xl p-12 text-center text-white">
          <h2 className="text-3xl font-bold mb-4">Want to know more about me?</h2>
          <p className="text-xl mb-8 opacity-90">
            Ask my AI assistant anything about my experience, skills, or projects!
          </p>
          <Link 
            to="/chat" 
            className="inline-flex items-center gap-2 bg-white text-blue-600 px-8 py-4 rounded-lg font-semibold hover:bg-gray-100 transition transform hover:scale-105"
          >
            Start Chatting <Code size={20} />
          </Link>
        </div>
      </motion.div>
    </div>
  );
};

export default Home;