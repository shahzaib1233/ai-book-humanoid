// Source analysis script for AI Robotics Textbook
const fs = require('fs');
const path = require('path');

console.log('Analyzing sources and citations in AI Robotics Textbook...\n');

// Get all markdown files in docs directory
const docsDir = 'docs';
const files = getAllMarkdownFiles(docsDir);

console.log(`Found ${files.length} markdown files to analyze\n`);

// Track sources and citations
let totalSources = 0;
let peerReviewedSources = 0;
let apaCitations = [];
let allCitations = [];

for (const file of files) {
    const content = fs.readFileSync(file, 'utf8');

    // Look for citations in various formats
    const citations = findCitations(content);
    allCitations.push(...citations);

    // Look for APA-style citations specifically
    const apaMatches = findAPACitations(content);
    apaCitations.push(...apaMatches);

    // Count sources mentioned in references/bibliography sections
    const sources = countSources(content);
    totalSources += sources;

    // Estimate peer-reviewed sources (this is a basic heuristic)
    const peerReviewed = estimatePeerReviewed(content);
    peerReviewedSources += peerReviewed;

    if (citations.length > 0 || sources > 0) {
        console.log(`${file}:`);
        console.log(`  Citations found: ${citations.length}`);
        console.log(`  APA citations: ${apaMatches.length}`);
        console.log(`  Estimated sources: ${sources}`);
        console.log(`  Estimated peer-reviewed: ${estimatePeerReviewed(fs.readFileSync(file, 'utf8'))}`);
        console.log('');
    }
}

console.log(`\n=== ANALYSIS SUMMARY ===`);
console.log(`Total citations found: ${allCitations.length}`);
console.log(`APA-style citations: ${apaCitations.length}`);
console.log(`Total estimated sources: ${totalSources}`);
console.log(`Estimated peer-reviewed sources: ${peerReviewedSources}`);

if (totalSources > 0) {
    const peerReviewPercentage = (peerReviewedSources / totalSources) * 100;
    console.log(`Peer-reviewed percentage: ${peerReviewPercentage.toFixed(1)}%`);

    const meetsMinSources = totalSources >= 20;
    const meetsPeerReviewThreshold = peerReviewPercentage >= 50;

    console.log(`\nRequirements Check:`);
    console.log(`✓ Minimum 20 sources: ${meetsMinSources ? 'YES' : 'NO'} (${totalSources}/20)`);
    console.log(`✓ 50%+ peer-reviewed: ${meetsPeerReviewThreshold ? 'YES' : 'NO'} (${peerReviewPercentage.toFixed(1)}%)`);
    console.log(`✓ Overall requirement: ${meetsMinSources && meetsPeerReviewThreshold ? 'YES' : 'NO'}`);

    if (!meetsMinSources) {
        console.log(`\nNeed ${20 - totalSources} more sources to meet minimum.`);
    }
    if (!meetsPeerReviewThreshold) {
        console.log(`\nNeed ${(Math.ceil(totalSources * 0.5) - peerReviewedSources)} more peer-reviewed sources to reach 50%.`);
    }
} else {
    console.log('\nNo sources detected. Need to add at least 20 sources with 50%+ peer-reviewed.');
}

// Print some example citations found
if (apaCitations.length > 0) {
    console.log(`\nExample APA citations found:`);
    for (let i = 0; i < Math.min(5, apaCitations.length); i++) {
        console.log(`- ${apaCitations[i]}`);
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

function findCitations(content) {
    // Look for various citation patterns
    const patterns = [
        /\[@\w+\]/g,           // [@author]
        /\[.*?@\w+.*?\]/g,     // [some text @author]
        /\(([^)]*?, \d{4})\)/g, // (Author, Year)
        /([A-Z][a-z]+ et al\.?, \d{4})/g, // Author et al., Year
        /([A-Z][a-z]+, \d{4})/g, // Author, Year
        /(\[[^\]]*? \d{4}[a-z]?\])/g, // [Author Year]
    ];

    const citations = [];
    patterns.forEach(pattern => {
        const matches = content.match(pattern) || [];
        citations.push(...matches);
    });

    // Remove duplicates
    return [...new Set(citations)];
}

function findAPACitations(content) {
    // Look specifically for APA-style citations
    const apaPatterns = [
        /\([A-Za-z\s,\-.]+,\s*\d{4}\)/g,     // (Author, Year)
        /[A-Za-z\s,\-.]+\s*\([A-Za-z\s,\-.]*\d{4}[a-z]?\)/g, // Author (Year)
        /(\[[A-Z][a-zA-Z,\s]+,\s*\d{4}\])/g, // [Author, Year] - alternative format
        /[A-Z][a-z]+,\s*[A-Z]\.\s*\(\d{4}\)/g, // Author, A. (Year)
        /[A-Z][a-z]+,\s*[A-Z]\.\s*&\s*[A-Z][a-z]+,\s*[A-Z]\.\s*\(\d{4}\)/g, // Author, A., & Author, B. (Year)
    ];

    const citations = [];
    apaPatterns.forEach(pattern => {
        const matches = content.match(pattern) || [];
        citations.push(...matches);
    });

    // Remove duplicates
    return [...new Set(citations)];
}

function countSources(content) {
    // Look for references/bibliography sections and count entries
    const lowerContent = content.toLowerCase();

    // Look for common bibliography section headers
    if (lowerContent.includes('references') || lowerContent.includes('bibliography') || lowerContent.includes('works cited')) {
        // Count lines that look like bibliography entries
        // Typically start with author names (capital letter) followed by year in parentheses
        const bibPattern = /^[A-Z][^a-z]*\d{4}/gm;
        const matches = content.match(bibPattern) || [];

        // Also count numbered references like "1.", "2.", etc.
        const numberedRefPattern = /^\d+\.\s[A-Z]/gm;
        const numberedMatches = content.match(numberedRefPattern) || [];

        return matches.length + numberedMatches.length;
    }

    return 0;
}

function estimatePeerReviewed(content) {
    // Heuristic to estimate peer-reviewed sources based on keywords
    const peerReviewKeywords = [
        'journal', 'conference', 'proceedings', 'acm', 'ieee', 'springer',
        'elsevier', 'wiley', 'nature', 'science', 'academic', 'scholarly',
        'research', 'published', 'peer', 'review', 'scientist', 'university',
        'institution', 'article', 'paper', 'thesis', 'dissertation'
    ];

    let count = 0;
    const lowerContent = content.toLowerCase();

    // Look for citation-like patterns that contain peer review keywords
    const citationPattern = /\([^)]+\)/g;
    const citations = content.match(citationPattern) || [];

    for (const citation of citations) {
        const citationLower = citation.toLowerCase();
        if (peerReviewKeywords.some(keyword => citationLower.includes(keyword))) {
            count++;
        }
    }

    // Also check for references section content
    const refSectionMatch = content.toLowerCase().match(/(#\s*references|#\s*bibliography)[\s\S]*?$/);
    if (refSectionMatch) {
        const refContent = refSectionMatch[0];
        for (const keyword of peerReviewKeywords) {
            if (refContent.toLowerCase().includes(keyword)) {
                count++;
            }
        }
    }

    return Math.max(0, count);
}