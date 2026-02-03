# Password Strength Analyzer

## SkillCraft Technology - Cybersecurity Internship
**Task 03:** Password Strength Assessment Tool

## Project Description
An advanced **Password Strength Checker** with a modern GUI that analyzes passwords based on multiple security criteria. This tool helps users create strong, secure passwords by providing real-time feedback on password strength and specific improvement suggestions.

## Features

- **Real-time Strength Analysis:** Live password strength meter as you type
- **Multi-criteria Validation:** Checks 5 essential password requirements
- **Visual Feedback:** Color-coded strength indicator
  - 🔴 Very Weak (20%)
  - 🟠 Weak (40%)
  - 🟡 Medium (60%)
  - 🔵 Strong (80%)
  - 🟢 Very Strong (100%)
- **Password Visibility Toggle:** Show/hide password option
- **Score System:** 0-5 point scoring based on criteria met
- **Detailed Criteria Display:** Clear visual indicators for each requirement

---

## Password Criteria Checked
1. **Length:** Minimum 8 characters
2. **Uppercase Letters:** Contains A-Z
3. **Lowercase Letters:** Contains a-z
4. **Numbers:** Contains 0-9
5. **Special Characters:** Contains !@#$%^&*()_+-=[]{}etc.

## Installation & Usage

### Prerequisites
- Python 3.x installed
- tkinter library (pre-installed with Python)

### Running the Application
1. **Clone or download this repository**
   ```bash
   git clone https://github.com/omkar102/SCT_CS_3.git
   cd SCT_CS_3
   ```

2. **Run the program**
   ```bash
   python password_strength_checker.py
   ```

3. **Using the Application**
   - Enter a password in the input field
   - Click the eye icon to show/hide password
   - Click **CHECK STRENGTH** or let it analyze in real-time
   - View the strength meter and score
   - Check which criteria are met (green checkmarks)

## 🔢 Example Analysis
**Password:** `Pass123`
- ❌ Length: Too short (7 characters)
- ✅ Uppercase: Contains 'P'
- ✅ Lowercase: Contains 'a', 's', 's'
- ✅ Numbers: Contains '1', '2', '3'
- ❌ Special Characters: None
- **Score:** 3/5 - **Medium Strength**

**Password:** `MyP@ssw0rd!2024`
- ✅ Length: 15 characters
- ✅ Uppercase: Contains 'M', 'P'
- ✅ Lowercase: Contains 'y', 's', 's', 'w', 'r', 'd'
- ✅ Numbers: Contains '0', '2', '0', '2', '4'
- ✅ Special Characters: Contains '@', '!'
- **Score:** 5/5 - **Very Strong**

## Technical Details
- **Language:** Python 3.12
- **GUI Framework:** Tkinter
- **Regex Module:** Python's `re` for pattern matching
- **Real-time Analysis:** Event-driven validation
- **Color Scheme:** Professional dark theme

## Password Security Tips
1. **Length matters:** Longer passwords are exponentially harder to crack
2. **Mix it up:** Combine uppercase, lowercase, numbers, and symbols
3. **Avoid common patterns:** No "password123" or "qwerty"
4. **Unique passwords:** Different password for each account
5. **Use a password manager:** Store complex passwords securely
6. **Enable 2FA:** Two-factor authentication adds extra security

## Security Considerations
This tool performs **client-side validation only**. For production use:
- Never transmit passwords in plain text
- Always hash passwords before storage (bcrypt, Argon2)
- Implement server-side validation
- Use HTTPS for all password-related operations
- Consider implementing CAPTCHA for brute-force protection

## Author
**Omkar Vivek Joshi**
- Cybersecurity Intern @ SkillCraft Technology
- [LinkedIn Profile](www.linkedin.com/in/omkar-joshi-b000b3388)
- [GitHub Profile](https://github.com/omkar102/SCT_CS_3)

## References

- [OWASP Password Guidelines](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [NIST Special Publication 800-63B](https://pages.nist.gov/800-63-3/sp800-63b.html)
