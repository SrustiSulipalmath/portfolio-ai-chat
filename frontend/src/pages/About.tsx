import React from 'react';
import { motion } from 'framer-motion';
import { User, Briefcase, GraduationCap, MapPin, Mail, Phone, Award } from 'lucide-react';
import { personalInfo, skills, experiences } from '../data/profile';

const About: React.FC = () => {
  return (
    <div className="container-custom py-12">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="space-y-12"
      >
        {/* Header */}
        <div className="text-center">
          <h1 className="text-4xl font-bold mb-4">
            About <span className="gradient-text">Me</span>
          </h1>
          <p className="text-xl text-gray-600 dark:text-gray-300 max-w-3xl mx-auto">
            Get to know me better - my background, skills, and what drives me as a developer.
          </p>
        </div>

        {/* Profile Card */}
        <div className="grid md:grid-cols-3 gap-8">
          <div className="md:col-span-1">
            <div className="card sticky top-24">
              <div className="flex flex-col items-center">
                {/* Profile Photo - Updated with actual image */}
                <div className="w-32 h-32 rounded-full overflow-hidden mb-4 border-4 border-blue-500">
                  <img 
                    src={personalInfo.profileImage}
                    alt={personalInfo.name}
                    className="w-full h-full object-cover"
                  />
                </div>
                <h2 className="text-2xl font-bold mb-2">{personalInfo.name}</h2>
                <p className="text-gray-600 dark:text-gray-400 mb-4">{personalInfo.title}</p>
                
                <div className="w-full space-y-3 mt-4">
                  <div className="flex items-center gap-3 text-gray-600 dark:text-gray-400">
                    <MapPin size={18} />
                    <span>{personalInfo.location}</span>
                  </div>
                  <div className="flex items-center gap-3 text-gray-600 dark:text-gray-400">
                    <Mail size={18} />
                    <a href={`mailto:${personalInfo.email}`} className="hover:text-blue-500">
                      {personalInfo.email}
                    </a>
                  </div>
                  <div className="flex items-center gap-3 text-gray-600 dark:text-gray-400">
                    <Phone size={18} />
                    <span>{personalInfo.phone}</span>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <div className="md:col-span-2 space-y-8">
            {/* Bio */}
            <div className="card">
              <h3 className="text-xl font-semibold mb-4 flex items-center gap-2">
                <User size={20} className="text-blue-500" /> About
              </h3>
              <p className="text-gray-600 dark:text-gray-400 leading-relaxed">
                {personalInfo.bio}
              </p>
            </div>

            {/* Experience */}
            <div className="card">
              <h3 className="text-xl font-semibold mb-4 flex items-center gap-2">
                <Briefcase size={20} className="text-blue-500" /> Experience
              </h3>
              <div className="space-y-6">
                {experiences.map((exp, index) => (
                  <div key={index} className="border-l-4 border-blue-500 pl-4">
                    <h4 className="font-semibold text-lg">{exp.position}</h4>
                    <p className="text-gray-600 dark:text-gray-400 mb-2">{exp.company} • {exp.startDate} - {exp.endDate}</p>
                    <ul className="list-disc list-inside text-gray-600 dark:text-gray-400 space-y-1">
                      {exp.description.map((item, i) => (
                        <li key={i}>{item}</li>
                      ))}
                    </ul>
                  </div>
                ))}
              </div>
            </div>

            {/* Education */}
            <div className="card">
              <h3 className="text-xl font-semibold mb-4 flex items-center gap-2">
                <GraduationCap size={20} className="text-blue-500" /> Education
              </h3>
              <div className="border-l-4 border-blue-500 pl-4">
                <h4 className="font-semibold text-lg">B.Tech in Computer Science</h4>
                <p className="text-gray-600 dark:text-gray-400">University of Technology • 2022-2026</p>
                <p className="text-gray-600 dark:text-gray-400 mt-2">CGPA: 8.5/10</p>
              </div>
            </div>
          </div>
        </div>

        {/* Skills Section */}
        <div className="card">
          <h3 className="text-2xl font-semibold mb-6 text-center">
            <span className="gradient-text">Technical Skills</span>
          </h3>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {skills.map((skill, index) => (
              <div key={index} className="space-y-2">
                <div className="flex justify-between items-center">
                  <span className="flex items-center gap-2">
                    <span className="text-xl">{skill.icon}</span>
                    <span>{skill.name}</span>
                  </span>
                  <span className="text-sm text-gray-600 dark:text-gray-400">{skill.level}%</span>
                </div>
                <div className="w-full bg-gray-200 dark:bg-gray-700 rounded-full h-2.5">
                  <motion.div
                    initial={{ width: 0 }}
                    animate={{ width: `${skill.level}%` }}
                    transition={{ duration: 1, delay: index * 0.1 }}
                    className="gradient-bg h-2.5 rounded-full"
                  />
                </div>
              </div>
            ))}
          </div>
        </div>
      </motion.div>
    </div>
  );
};

export default About;