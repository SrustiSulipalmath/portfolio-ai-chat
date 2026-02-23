import React from 'react';
import { Link } from 'react-router-dom';

const Header: React.FC = () => {
  return (
    <header className="bg-white dark:bg-gray-800 shadow-sm">
      <div className="container-custom py-4">
        <nav>
          {/* Navigation will be in Navbar component */}
        </nav>
      </div>
    </header>
  );
};

export default Header;