#!/bin/bash
# Quick start script for immigration automation

echo "╔══════════════════════════════════════════════════════════╗"
echo "║   Immigration Website Automation - Quick Start          ║"
echo "╚══════════════════════════════════════════════════════════╝"
echo ""

# Run validation
echo "📋 Step 1: Validating project structure..."
python3 validate.py
validation_result=$?

if [ $validation_result -ne 0 ]; then
    echo ""
    echo "❌ Validation failed. Please fix the errors above."
    exit 1
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "🎉 Project is ready!"
echo ""
echo "📚 Next Steps:"
echo ""
echo "1️⃣  Push to GitHub:"
echo "    git init"
echo "    git add ."
echo "    git commit -m 'Initial commit: Immigration automation'"
echo "    git remote add origin YOUR_GITHUB_REPO_URL"
echo "    git push -u origin main"
echo ""
echo "2️⃣  Configure GitHub Secrets:"
echo "    • Go to: Settings → Secrets and variables → Actions"
echo "    • Add: FTP_HOST, FTP_USERNAME, FTP_PASSWORD"
echo "    • See SETUP_GUIDE.md for details"
echo ""
echo "3️⃣  Enable GitHub Actions:"
echo "    • Go to Actions tab"
echo "    • Click 'I understand my workflows, go ahead and enable them'"
echo ""
echo "4️⃣  Run the workflow:"
echo "    • Actions tab → Update Immigration News → Run workflow"
echo ""
echo "5️⃣  Integrate with your website:"
echo "    • See examples/integration-example.html"
echo "    • Or follow SETUP_GUIDE.md"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "📖 Documentation:"
echo "   • Full guide: SETUP_GUIDE.md"
echo "   • Technical details: README.md"
echo "   • Example integration: examples/integration-example.html"
echo ""
echo "✅ You're all set! Good luck with your automation!"
echo ""
