"""
Resume parsing and management service
"""
import os
import aiofiles
import hashlib
from typing import Optional, Dict
import logging
from datetime import datetime
import json

from app.config.settings import settings

logger = logging.getLogger(__name__)

class ResumeManager:
    """Manages resume loading and caching"""
    
    def __init__(self):
        self.resume_path = settings.RESUME_PATH
        self.cached_content = None
        self.cached_hash = None
        self.last_modified = None
        
    async def load_resume(self) -> str:
        """
        Load resume content from file with caching
        
        Returns:
            Resume content as string
        """
        try:
            # Check if file exists
            if not os.path.exists(self.resume_path):
                logger.error(f"Resume file not found at {self.resume_path}")
                return self._get_default_resume()
            
            # Get file stats
            stat = os.stat(self.resume_path)
            current_modified = stat.st_mtime
            
            # Check cache
            if (self.cached_content is not None and 
                self.last_modified == current_modified):
                return self.cached_content
            
            # Read file
            async with aiofiles.open(self.resume_path, 'r', encoding='utf-8') as f:
                content = await f.read()
            
            # Update cache
            self.cached_content = content
            self.last_modified = current_modified
            self.cached_hash = hashlib.md5(content.encode()).hexdigest()
            
            logger.info(f"Resume loaded successfully. Size: {len(content)} chars")
            return content
            
        except Exception as e:
            logger.error(f"Error loading resume: {str(e)}")
            return self._get_default_resume()
    
    def _get_default_resume(self) -> str:
        """Return default resume structure if file not found"""
        return """# Professional Resume

## Skills
- Frontend Development (React, TypeScript, JavaScript)
- Backend Development (Python, Node.js)
- Database Management (SQL, MongoDB)
- Version Control (Git)

## Experience
- Software Developer Intern (2024-Present)
- Teaching Assistant (2023-2024)

## Education
- Bachelor's in Computer Science (2022-2026)

## Projects
- Portfolio Website with AI Chat
- E-commerce Platform
- Task Management Application
"""
    
    async def update_resume(self, new_content: str) -> bool:
        """
        Update resume file with new content
        
        Args:
            new_content: New resume content
            
        Returns:
            Success status
        """
        try:
            # Create backup
            if os.path.exists(self.resume_path):
                backup_path = f"{self.resume_path}.backup.{datetime.now().timestamp()}"
                os.rename(self.resume_path, backup_path)
            
            # Write new content
            async with aiofiles.open(self.resume_path, 'w', encoding='utf-8') as f:
                await f.write(new_content)
            
            # Clear cache
            self.cached_content = None
            self.cached_hash = None
            self.last_modified = None
            
            logger.info("Resume updated successfully")
            return True
            
        except Exception as e:
            logger.error(f"Error updating resume: {str(e)}")
            return False
    
    async def get_resume_metadata(self) -> Dict:
        """Get resume metadata"""
        try:
            if os.path.exists(self.resume_path):
                stat = os.stat(self.resume_path)
                return {
                    "exists": True,
                    "size": stat.st_size,
                    "last_modified": datetime.fromtimestamp(stat.st_mtime).isoformat(),
                    "hash": self.cached_hash
                }
            else:
                return {
                    "exists": False,
                    "size": 0,
                    "last_modified": None,
                    "hash": None
                }
        except Exception as e:
            logger.error(f"Error getting resume metadata: {str(e)}")
            return {}

# Create resume manager instance
resume_manager = ResumeManager()

# Convenience function
async def load_resume() -> str:
    """Wrapper function for ResumeManager.load_resume"""
    return await resume_manager.load_resume()