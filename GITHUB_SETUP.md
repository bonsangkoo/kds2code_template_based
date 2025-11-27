# GitHub Setup Instructions

This guide will help you push the KDS2Code template_based_v2 project to GitHub and share it with your students.

## Prerequisites

- A GitHub account (create one at https://github.com if you don't have one)
- Git installed on your computer (already done)
- The project is already initialized with git and has an initial commit

## Step 1: Create a New Repository on GitHub

1. Go to https://github.com and log in
2. Click the "+" icon in the top right corner
3. Select "New repository"
4. Fill in the repository details:
   - **Repository name**: `kds2code-template-based` (or your preferred name)
   - **Description**: "KDS2Code: Template-Based Pipeline for Korean Building Code Automation"
   - **Visibility**: Choose "Public" (so students can access it) or "Private" (if you want to control access)
   - **DO NOT** initialize with README, .gitignore, or license (we already have these)
5. Click "Create repository"

## Step 2: Connect Your Local Repository to GitHub

After creating the repository, GitHub will show you a page with setup instructions. Use the commands for "push an existing repository from the command line":

```bash
cd "/Users/bonsangkoo/My projects 2025/kds2code/template_based_v2"

# Add the remote repository (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/kds2code-template-based.git

# Rename the branch to main (if needed)
git branch -M main

# Push to GitHub
git push -u origin main
```

**Example** (if your GitHub username is "profsmith"):
```bash
git remote add origin https://github.com/profsmith/kds2code-template-based.git
git branch -M main
git push -u origin main
```

## Step 3: Verify Upload

1. Go to your repository URL: `https://github.com/YOUR_USERNAME/kds2code-template-based`
2. You should see all the files and the README.md displayed
3. Verify that the project structure is visible

## Step 4: Share with Students

### Option A: Public Repository

If your repository is public, simply share the URL:

```
https://github.com/YOUR_USERNAME/kds2code-template-based
```

Students can clone it with:
```bash
git clone https://github.com/YOUR_USERNAME/kds2code-template-based.git
cd kds2code-template-based
```

### Option B: Private Repository

If your repository is private, you have several options:

**Method 1: Add collaborators**
1. Go to repository Settings > Collaborators
2. Click "Add people"
3. Add each student by their GitHub username or email

**Method 2: Use GitHub Classroom** (recommended for courses)
1. Go to https://classroom.github.com
2. Create a classroom and assignment
3. Students get individual copies when they accept the assignment

**Method 3: Create a Release (for read-only distribution)**
1. Go to your repository
2. Click "Releases" > "Create a new release"
3. Tag version (e.g., v1.0)
4. Upload a ZIP of the project
5. Students can download without needing git

## Step 5: Student Instructions

Share this message with your students:

---

### For Students: Getting Started with KDS2Code

**Clone the repository:**
```bash
git clone https://github.com/YOUR_USERNAME/kds2code-template-based.git
cd kds2code-template-based
```

**Set up your environment:**
```bash
# Create virtual environment
python3 -m venv venv

# Activate it (macOS/Linux)
source venv/bin/activate

# Activate it (Windows)
# venv\Scripts\activate

# Install dependencies
pip install openai python-dotenv pdfplumber

# Set up your OpenAI API key
echo "OPENAI_API_KEY=your_key_here" > .env
```

**Read the documentation:**
- Start with `README.md` for overview and setup
- Check `DIRECTORY_ORGANIZATION.md` for detailed phase descriptions
- Explore `phase_4_generation/` for the main code generation pipeline

**Try running the pipeline:**
```bash
# Generate code for ground truth rules (faster test)
cd phase_4_generation
python3 regenerate_gt_only.py
```

---

## Step 6: Keep Repository Updated

When you make changes, push updates:

```bash
cd "/Users/bonsangkoo/My projects 2025/kds2code/template_based_v2"
git add .
git commit -m "Update project files"
git push
```

Students can get updates:
```bash
git pull
```

## Troubleshooting

### Authentication Issues

If you encounter authentication errors when pushing:

**Option 1: Use Personal Access Token (recommended)**
1. Go to GitHub Settings > Developer settings > Personal access tokens > Tokens (classic)
2. Click "Generate new token (classic)"
3. Select scopes: `repo` (full control of private repositories)
4. Copy the token
5. When git asks for password, use the token instead

**Option 2: Use SSH**
```bash
# Generate SSH key (if you don't have one)
ssh-keygen -t ed25519 -C "your_email@example.com"

# Add to GitHub: Settings > SSH and GPG keys > New SSH key
# Paste contents of ~/.ssh/id_ed25519.pub

# Change remote to SSH
git remote set-url origin git@github.com:YOUR_USERNAME/kds2code-template-based.git
```

### Large Files Warning

If you see warnings about large files:
- Check if any PDF files or large datasets are included
- Consider using Git LFS: `git lfs install` and `git lfs track "*.pdf"`
- Or exclude them in `.gitignore` and provide download links instead

### Repository Already Exists

If you get "repository already exists" error:
```bash
# Remove the remote and re-add with correct URL
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/kds2code-template-based.git
git push -u origin main
```

## Additional GitHub Features for Teaching

### Create a Wiki
1. Go to repository > Settings > Features
2. Enable "Wikis"
3. Add course materials, FAQs, troubleshooting guides

### Use Issues for Q&A
- Students can create issues for questions
- Tag them with labels: "question", "bug", "enhancement"
- You can reference code directly in answers

### Set up GitHub Actions (Optional)
- Automatically run tests when students push code
- Validate code generation outputs
- Check for common errors

### Create Branches for Exercises
```bash
# Create exercise branches
git checkout -b exercise-1-extraction
git push -u origin exercise-1-extraction

git checkout main
git checkout -b exercise-2-generation
git push -u origin exercise-2-generation
```

Students can switch between exercises:
```bash
git checkout exercise-1-extraction
```

## Quick Reference Card for Students

Create a file called `QUICK_START.md`:

```markdown
# Quick Start

1. Clone: `git clone <repo-url>`
2. Setup: `python3 -m venv venv && source venv/bin/activate`
3. Install: `pip install openai python-dotenv pdfplumber`
4. Configure: Create `.env` with your OPENAI_API_KEY
5. Test: `cd phase_4_generation && python3 regenerate_gt_only.py`
6. Read: Start with README.md

Need help? Check the Issues tab or contact [your-email]
```

## License Recommendation

Consider adding a LICENSE file. For educational projects:

- **MIT License**: Very permissive, students can do anything
- **Apache 2.0**: Includes patent protection
- **GPL v3**: Requires derivative works to be open source
- **Creative Commons BY**: For documentation/educational content

To add a license:
1. Go to repository on GitHub
2. Click "Add file" > "Create new file"
3. Name it "LICENSE"
4. Click "Choose a license template"
5. Select and commit

---

**Summary:**

Your repository is now ready! Once you push to GitHub:
1. Share the URL with students
2. They clone, setup, and start learning
3. You can update anytime with `git push`
4. Students pull updates with `git pull`

**Your next command:**
```bash
cd "/Users/bonsangkoo/My projects 2025/kds2code/template_based_v2"
git remote add origin https://github.com/YOUR_USERNAME/kds2code-template-based.git
git push -u origin main
```

Good luck with your course!
