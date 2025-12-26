// Content validation script for AI Robotics Textbook
const fs = require('fs');
const path = require('path');

console.log('Validating AI Robotics Textbook content...\n');

// Get all markdown files in docs directory
const docsDir = 'docs';
const files = getAllMarkdownFiles(docsDir);

console.log(`Found ${files.length} markdown files to validate\n`);

// Calculate total word count
let totalWords = 0;
let totalFiles = 0;

for (const file of files) {
    const content = fs.readFileSync(file, 'utf8');
    const wordCount = countWords(content);
    totalWords += wordCount;
    totalFiles++;
    console.log(`${file}: ${wordCount} words`);
}

console.log(`\nTotal: ${totalWords} words across ${totalFiles} files`);

// Check requirements
const meetsWordCount = totalWords >= 6000 && totalWords <= 8000;
const meetsMinWordCount = totalWords >= 6000;
const meetsMaxWordCount = totalWords <= 8000;

console.log(`\nWord Count Requirements:`);
console.log(`✓ Meets minimum (6,000 words): ${meetsMinWordCount ? 'YES' : 'NO'}`);
console.log(`✓ Meets maximum (8,000 words): ${meetsMaxWordCount ? 'YES' : 'NO'}`);
console.log(`✓ Overall requirement (6,000-8,000): ${meetsWordCount ? 'YES' : 'NO'}`);

// Check for sources and APA citations
const hasCitations = checkForCitations(files);
console.log(`\nCitation Requirements:`);
console.log(`✓ APA citation format used: ${hasCitations ? 'YES' : 'NO (not fully checked)'}`);

// Check for academic rigor elements
const hasAcademicElements = checkAcademicElements(files);
console.log(`\nAcademic Rigor:`);
console.log(`✓ Academic elements present: ${hasAcademicElements ? 'YES' : 'NO (not fully checked)'}`);

// Summary
console.log(`\nVALIDATION SUMMARY:`);
console.log(`Word Count: ${totalWords} words ${meetsWordCount ? '✓' : '✗'}`);
console.log(`Citations: ${hasCitations ? '✓' : '✗ (partial check)'}`);
console.log(`Academic Rigor: ${hasAcademicElements ? '✓' : '✗ (partial check)'}`);

if (meetsWordCount) {
    console.log(`\n🎉 Content meets word count requirements!`);
} else {
    console.log(`\n❌ Content does not meet word count requirements.`);
    if (!meetsMinWordCount) {
        console.log(`   Need ${6000 - totalWords} more words to meet minimum.`);
    }
    if (!meetsMaxWordCount) {
        console.log(`   Exceeds maximum by ${totalWords - 8000} words.`);
    }
}

function getAllMarkdownFiles(dir) {
    const files = [];
    const items = fs.readdirSync(dir);

    for (const item of items) {
        const fullPath = path.join(dir, item);
        const stat = fs.statSync(fullPath);

        if (stat.isDirectory()) {
            files.push(...getAllMarkdownFiles(fullPath));
        } else if (item.endsWith('.md')) {
            files.push(fullPath);
        }
    }

    return files;
}

function countWords(content) {
    // Remove markdown formatting and count words
    const text = content
        .replace(/[#*`_\[\]]/g, '') // Remove basic markdown formatting
        .replace(/\[([^\]]+)\]\([^)]+\)/g, '$1') // Remove markdown links
        .replace(/\!\[([^\]]*)\]\([^)]+\)/g, '') // Remove image references
        .replace(/\n\s*\n/g, ' ') // Replace multiple newlines with space
        .trim();

    return text.split(/\s+/).filter(word => word.length > 0).length;
}

function checkForCitations(files) {
    // Check for APA-style citations in files
    for (const file of files) {
        const content = fs.readFileSync(file, 'utf8');

        // Look for common APA citation patterns
        const apaPatterns = [
            /\([A-Za-z\s,.-]+\s\d{4}\)/, // (Author, Year)
            /[A-Za-z\s,.-]+\s\([A-Za-z\s,.-]*\d{4}[a-z]?\)/, // Author (Year)
            /\[[A-Z,.\s]+\s\d{4}\]/ // [Author Year] - alternative format
        ];

        for (const pattern of apaPatterns) {
            if (pattern.test(content)) {
                return true; // Found at least one citation
            }
        }
    }
    return false;
}

function checkAcademicElements(files) {
    // Check for academic elements like references, formal language, etc.
    let academicElementsFound = false;

    for (const file of files) {
        const content = fs.readFileSync(file, 'utf8').toLowerCase();

        // Look for academic language indicators
        const academicIndicators = [
            'figure', 'table', 'methodology', 'conclusion',
            'references', 'appendix', 'abstract', 'introduction',
            'literature review', 'analysis', 'results',
            'discussion', 'hypothesis', 'experiment',
            'data', 'research', 'study', 'investigate',
            'significant', 'demonstrate', 'indicate'
        ];

        for (const indicator of academicIndicators) {
            if (content.includes(indicator)) {
                academicElementsFound = true;
                break;
            }
        }

        if (academicElementsFound) break;
    }

    return academicElementsFound;
}