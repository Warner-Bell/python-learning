#!/usr/bin/env python3
"""
🏆 CERTIFICATE GENERATOR
========================

Generate your Python Learning completion certificate!
Usage: python scripts/generate_certificate.py

This creates a text-based certificate you can save or print. Progress is read
from your exercises/ files: a lesson counts once no "YOUR CODE HERE" / "TODO"
markers remain. The certificate is written to certificates/ at the repo root.
"""

from datetime import datetime
import hashlib
import os

from progress_common import (
    CERTIFICATES_DIR, TOTAL_LESSONS, LESSON_POINTS,
    completed_lessons, estimated_lesson_points,
)

def get_user_info():
    """Get user information for certificate"""
    print("\n" + "="*60)
    print("🏆 PYTHON LEARNING CERTIFICATE GENERATOR")
    print("="*60 + "\n")
    
    name = input("Enter your full name: ").strip()
    
    # Calculate stats from finished exercise files
    lessons_completed = len(completed_lessons())
    total_lessons = TOTAL_LESSONS
    completion_percentage = (lessons_completed / total_lessons) * 100
    estimated_points = estimated_lesson_points(lessons_completed)
    
    return {
        "name": name,
        "date": datetime.now().strftime("%B %d, %Y"),
        "lessons_completed": lessons_completed,
        "total_lessons": total_lessons,
        "completion_percentage": completion_percentage,
        "estimated_points": estimated_points
    }

def generate_certificate(info):
    """Generate certificate text"""
    
    # Determine achievement level
    if info["completion_percentage"] >= 100:
        achievement = "PYTHON MASTER"
        emoji = "👑"
    elif info["completion_percentage"] >= 80:
        achievement = "PYTHON EXPERT"
        emoji = "⭐"
    elif info["completion_percentage"] >= 60:
        achievement = "PYTHON ADVANCED"
        emoji = "🚀"
    elif info["completion_percentage"] >= 40:
        achievement = "PYTHON INTERMEDIATE"
        emoji = "💻"
    else:
        achievement = "PYTHON APPRENTICE"
        emoji = "🔧"
    
    certificate = f"""
╔══════════════════════════════════════════════════════════════════════════╗
║                                                                          ║
║                    🐍 CERTIFICATE OF ACHIEVEMENT 🐍                      ║
║                                                                          ║
║                          Python Learning Suite                           ║
║                                                                          ║
╠══════════════════════════════════════════════════════════════════════════╣
║                                                                          ║
║                          This certifies that                             ║
║                                                                          ║
║                          {info["name"].center(42)}                          ║
║                                                                          ║
║                    has successfully completed the                        ║
║                                                                          ║
║                   PYTHON FUNDAMENTALS TRAINING PROGRAM                   ║
║                                                                          ║
║                  demonstrating proficiency in Python                     ║
║                  programming through hands-on learning                   ║
║                                                                          ║
╠══════════════════════════════════════════════════════════════════════════╣
║                                                                          ║
║  📊 ACHIEVEMENT SUMMARY                                                  ║
║                                                                          ║
║  Lessons Completed:  {str(info["lessons_completed"]).ljust(2)} / {info["total_lessons"]}                                            ║
║  Completion Rate:    {f"{info['completion_percentage']:.1f}%".ljust(6)}                                           ║
║  Points Earned:      {str(info["estimated_points"]).ljust(4)} / {LESSON_POINTS}                                         ║
║  Achievement Level:  {achievement.ljust(20)} {emoji}                          ║
║                                                                          ║
╠══════════════════════════════════════════════════════════════════════════╣
║                                                                          ║
║  🎓 SKILLS MASTERED                                                      ║
║                                                                          ║
║  ✓ Variables and Data Types      ✓ Error Handling                       ║
║  ✓ Operations and Math            ✓ Dictionaries                        ║
║  ✓ String Manipulation            ✓ File Operations                     ║
║  ✓ Lists and Collections          ✓ Problem Solving                     ║
║  ✓ Conditional Logic              ✓ Code Organization                   ║
║  ✓ Loops and Iteration            ✓ Best Practices                      ║
║  ✓ Functions                                                             ║
║                                                                          ║
╠══════════════════════════════════════════════════════════════════════════╣
║                                                                          ║
║  Date of Completion: {info["date"].ljust(20)}                                    ║
║                                                                          ║
║  Authorized by: Python Learning Suite                                    ║
║  Certificate ID: PY-{datetime.now().strftime("%Y%m%d")}-{int(hashlib.sha256(info["name"].encode()).hexdigest(), 16) % 10000:04d}                                  ║
║                                                                          ║
╚══════════════════════════════════════════════════════════════════════════╝

                    🎉 CONGRATULATIONS! 🎉
                    
        You've demonstrated dedication, perseverance, and skill
              in mastering Python programming fundamentals.
                    
                Keep coding, keep learning, keep growing!
                    
                    www.python.org | #PythonLearning
"""
    
    return certificate

def save_certificate(certificate, name):
    """Save certificate to file"""
    # Create certificates directory (at the repo root) if it doesn't exist
    os.makedirs(CERTIFICATES_DIR, exist_ok=True)
    
    # Generate filename
    safe_name = "".join(c for c in name if c.isalnum() or c in (' ', '-', '_')).strip()
    safe_name = safe_name.replace(' ', '_') or "learner"
    filename = os.path.join(CERTIFICATES_DIR, f"{safe_name}_Python_Certificate_{datetime.now().strftime('%Y%m%d')}.txt")
    
    # Save to file
    with open(filename, "w", encoding="utf-8") as f:
        f.write(certificate)
    
    return filename

def main():
    """Main function"""
    try:
        # Get user info
        info = get_user_info()
        
        # Generate certificate
        certificate = generate_certificate(info)
        
        # Display certificate
        print("\n" + certificate)
        
        # Ask to save
        save = input("\nWould you like to save this certificate? (yes/no): ").strip().lower()
        
        if save in ['yes', 'y']:
            filename = save_certificate(certificate, info["name"])
            print(f"\n✅ Certificate saved to: {os.path.relpath(filename)}")
            print("\n💡 You can open this file in any text editor or print it!")
        
        print("\n" + "="*60)
        print("🎊 Congratulations on your achievement!")
        print("="*60 + "\n")
        
        # Additional message based on completion
        if info["completion_percentage"] < 100:
            remaining = info["total_lessons"] - info["lessons_completed"]
            print(f"💪 Keep going! Only {remaining} lesson(s) left to complete!")
            print("   You're so close to Python Master status!\n")
        else:
            print("👑 You've achieved Python Master status!")
            print("   Ready for the capstone project?\n")
    
    except KeyboardInterrupt:
        print("\n\nCertificate generation cancelled.")
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    main()
