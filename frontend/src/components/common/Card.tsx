import React from 'react';
import { motion } from 'framer-motion';

interface CardProps {
  children: React.ReactNode;
  className?: string;
  animate?: boolean;
  onClick?: () => void;
}

const Card: React.FC<CardProps> = ({ children, className = '', animate = true, onClick }) => {
  const Component = animate ? motion.div : 'div';
  
  return (
    <Component
      whileHover={animate ? { y: -5, transition: { duration: 0.2 } } : undefined}
      className={`card ${className} ${onClick ? 'cursor-pointer' : ''}`}
      onClick={onClick}
    >
      {children}
    </Component>
  );
};

export default Card;