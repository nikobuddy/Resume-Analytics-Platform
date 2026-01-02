/**
 * Modern Dashboard JavaScript
 */

let currentSort = { column: null, direction: 'asc' };
let allResumes = [];
let filteredResumes = [];

function initializeCharts(analytics) {
    // Status Distribution Chart
    const statusCtx = document.getElementById('statusChart');
    if (statusCtx && analytics.status_distribution) {
        const ctx = statusCtx.getContext('2d');
        const statusData = analytics.status_distribution;
        new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: Object.keys(statusData),
                datasets: [{
                    data: Object.values(statusData),
                    backgroundColor: [
                        'rgba(16, 185, 129, 0.8)',
                        'rgba(245, 158, 11, 0.8)',
                        'rgba(239, 68, 68, 0.8)'
                    ],
                    borderColor: [
                        '#10b981',
                        '#f59e0b',
                        '#ef4444'
                    ],
                    borderWidth: 3,
                    hoverOffset: 8
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: {
                            padding: 20,
                            font: {
                                size: 12,
                                weight: '600'
                            },
                            usePointStyle: true
                        }
                    },
                    tooltip: {
                        backgroundColor: 'rgba(0, 0, 0, 0.8)',
                        padding: 12,
                        callbacks: {
                            label: function(context) {
                                const label = context.label || '';
                                const value = context.parsed || 0;
                                const total = analytics.total_resumes;
                                const percentage = total > 0 ? ((value / total) * 100).toFixed(1) : 0;
                                return `${label}: ${value} (${percentage}%)`;
                            }
                        }
                    }
                },
                cutout: '65%'
            }
        });
    }

    // Extraction Status Chart
    const extractionCtx = document.getElementById('extractionChart');
    if (extractionCtx) {
        const ctx = extractionCtx.getContext('2d');
        new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: ['With Email', 'With Phone', 'With Skills', 'With Education', 'With Experience'],
                datasets: [{
                    data: [
                        analytics.with_email,
                        analytics.with_phone,
                        analytics.with_skills,
                        analytics.with_education,
                        analytics.with_experience
                    ],
                    backgroundColor: [
                        'rgba(16, 185, 129, 0.8)',
                        'rgba(59, 130, 246, 0.8)',
                        'rgba(99, 102, 241, 0.8)',
                        'rgba(245, 158, 11, 0.8)',
                        'rgba(139, 92, 246, 0.8)'
                    ],
                    borderColor: [
                        '#10b981',
                        '#3b82f6',
                        '#6366f1',
                        '#f59e0b',
                        '#8b5cf6'
                    ],
                    borderWidth: 2,
                    hoverOffset: 4
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: {
                            padding: 15,
                            font: {
                                size: 12,
                                weight: '500'
                            },
                            usePointStyle: true,
                            padding: 15
                        }
                    },
                    tooltip: {
                        backgroundColor: 'rgba(0, 0, 0, 0.8)',
                        padding: 12,
                        titleFont: {
                            size: 14,
                            weight: '600'
                        },
                        bodyFont: {
                            size: 13
                        },
                        callbacks: {
                            label: function(context) {
                                const label = context.label || '';
                                const value = context.parsed || 0;
                                const total = analytics.total_resumes;
                                const percentage = total > 0 ? ((value / total) * 100).toFixed(1) : 0;
                                return `${label}: ${value} (${percentage}%)`;
                            }
                        }
                    }
                },
                cutout: '60%'
            }
        });
    }

    // Top Skills Chart
    const skillsCtx = document.getElementById('skillsChart');
    if (skillsCtx && analytics.top_skills && analytics.top_skills.length > 0) {
        const top10 = analytics.top_skills.slice(0, 10);
        const ctx = skillsCtx.getContext('2d');
        new Chart(ctx, {
            type: 'bar',
            data: {
                labels: top10.map(s => s.skill),
                datasets: [{
                    label: 'Count',
                    data: top10.map(s => s.count),
                    backgroundColor: 'rgba(99, 102, 241, 0.8)',
                    borderColor: '#6366f1',
                    borderWidth: 1,
                    borderRadius: 8
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                indexAxis: 'y',
                plugins: {
                    legend: {
                        display: false
                    },
                    tooltip: {
                        backgroundColor: 'rgba(0, 0, 0, 0.8)',
                        padding: 12,
                        callbacks: {
                            label: function(context) {
                                return `Count: ${context.parsed.x}`;
                            }
                        }
                    }
                },
                scales: {
                    x: {
                        beginAtZero: true,
                        ticks: {
                            stepSize: 1,
                            font: {
                                size: 11
                            }
                        },
                        grid: {
                            color: 'rgba(0, 0, 0, 0.05)'
                        }
                    },
                    y: {
                        ticks: {
                            font: {
                                size: 11
                            }
                        },
                        grid: {
                            display: false
                        }
                    }
                }
            }
        });
    }
}

function initializeTable() {
    // Get all resume rows
    const table = document.getElementById('resumesTable');
    if (!table) return;

    const tbody = table.querySelector('tbody');
    if (!tbody) return;

    allResumes = Array.from(tbody.querySelectorAll('tr'));
    filteredResumes = [...allResumes];
    
    // Load saved column widths
    setTimeout(() => {
        loadColumnWidths();
        initializeColumnResize();
    }, 100);

    // Initialize search
    const searchInput = document.getElementById('searchInput');
    const clearSearch = document.getElementById('clearSearch');

    if (searchInput) {
        searchInput.addEventListener('input', function() {
            const searchTerm = this.value.toLowerCase().trim();
            
            if (searchTerm) {
                clearSearch.style.display = 'block';
            } else {
                clearSearch.style.display = 'none';
            }

            filterTable();
        });
    }

    if (clearSearch) {
        clearSearch.addEventListener('click', function() {
            searchInput.value = '';
            clearSearch.style.display = 'none';
            filterTable();
        });
    }

    // Initialize status filter
    const statusFilter = document.getElementById('statusFilter');
    if (statusFilter) {
        statusFilter.addEventListener('change', function() {
            filterTable();
        });
    }

    // Initialize sorting
    const sortableHeaders = table.querySelectorAll('th.sortable .col-header-content');
    sortableHeaders.forEach(headerContent => {
        headerContent.addEventListener('click', function(e) {
            e.stopPropagation();
            const th = this.closest('th');
            const column = th.dataset.sort;
            sortTable(column);
        });
    });

    updateVisibleCount();
}

function filterTable() {
    const searchTerm = document.getElementById('searchInput')?.value.toLowerCase().trim() || '';
    const statusFilter = document.getElementById('statusFilter')?.value || '';

    filteredResumes = allResumes.filter(row => {
        const text = row.textContent.toLowerCase();
        const status = row.dataset.status || '';

        const matchesSearch = !searchTerm || text.includes(searchTerm);
        const matchesStatus = !statusFilter || status.toLowerCase() === statusFilter.toLowerCase();

        return matchesSearch && matchesStatus;
    });

    // Update table
    const tbody = document.querySelector('#resumesTable tbody');
    if (tbody) {
        tbody.innerHTML = '';
        filteredResumes.forEach(row => tbody.appendChild(row.cloneNode(true)));
    }

    // Re-apply sort if active
    if (currentSort.column) {
        sortTable(currentSort.column, false);
    }

    updateVisibleCount();
}

function sortTable(column, toggle = true) {
    if (toggle && currentSort.column === column) {
        currentSort.direction = currentSort.direction === 'asc' ? 'desc' : 'asc';
    } else {
        currentSort.column = column;
        currentSort.direction = 'asc';
    }

    // Update header icons
    document.querySelectorAll('th.sortable').forEach(header => {
        header.classList.remove('active');
        const icon = header.querySelector('.col-header-content i');
        if (icon) {
            icon.className = 'fas fa-sort';
        }
    });

    const activeHeader = document.querySelector(`th[data-sort="${column}"]`);
    if (activeHeader) {
        activeHeader.classList.add('active');
        const icon = activeHeader.querySelector('.col-header-content i');
        if (icon) {
            icon.className = currentSort.direction === 'asc' 
                ? 'fas fa-sort-up' 
                : 'fas fa-sort-down';
        }
    }

    // Sort rows
    const tbody = document.querySelector('#resumesTable tbody');
    if (!tbody) return;

    const rows = Array.from(tbody.querySelectorAll('tr'));

    rows.sort((a, b) => {
        let aValue, bValue;

        switch(column) {
            case 'name':
                aValue = a.dataset.name || a.querySelector('.name-primary')?.textContent.trim() || '';
                bValue = b.dataset.name || b.querySelector('.name-primary')?.textContent.trim() || '';
                break;
            case 'email':
                aValue = a.dataset.email || a.querySelector('.email-link .email-text')?.textContent.trim() || '';
                bValue = b.dataset.email || b.querySelector('.email-link .email-text')?.textContent.trim() || '';
                break;
            case 'phone':
                aValue = a.dataset.phone || a.querySelector('.phone-link .phone-text')?.textContent.trim() || '';
                bValue = b.dataset.phone || b.querySelector('.phone-link .phone-text')?.textContent.trim() || '';
                break;
            case 'status':
                aValue = a.querySelector('.status-badge')?.textContent.trim() || '';
                bValue = b.querySelector('.status-badge')?.textContent.trim() || '';
                break;
            default:
                return 0;
        }

        if (aValue < bValue) return currentSort.direction === 'asc' ? -1 : 1;
        if (aValue > bValue) return currentSort.direction === 'asc' ? 1 : -1;
        return 0;
    });

    // Re-append sorted rows
    rows.forEach(row => tbody.appendChild(row));
}

function updateVisibleCount() {
    const visibleCount = document.getElementById('visibleCount');
    if (visibleCount) {
        const count = filteredResumes.length;
        visibleCount.textContent = count;
    }
}

function exportTable() {
    const table = document.getElementById('resumesTable');
    if (!table) return;

    let csv = [];
    const rows = table.querySelectorAll('tr');

    // Get headers
    const headers = [];
    table.querySelectorAll('thead th').forEach(th => {
        const text = th.textContent.trim();
        if (text && !text.includes('fa-sort')) {
            headers.push(text);
        }
    });
    csv.push(headers.join(','));

    // Get data rows
    table.querySelectorAll('tbody tr').forEach(row => {
        const cols = [];
        row.querySelectorAll('td').forEach((td, index) => {
            let text = '';
            if (index === 0) {
                // Name column
                const name = td.querySelector('.name-primary')?.textContent.trim() || '';
                const filename = td.querySelector('.name-secondary')?.textContent.trim() || '';
                text = `${name} (${filename})`;
            } else if (index === 1) {
                // Email
                text = td.querySelector('.email-text')?.textContent.trim() || 'Not available';
            } else if (index === 2) {
                // Phone
                text = td.querySelector('.phone-text')?.textContent.trim() || 'Not available';
            } else if (index === 3) {
                // Skills
                const skills = Array.from(td.querySelectorAll('.skill-tag')).map(s => s.textContent.trim()).join('; ');
                const more = td.querySelector('.skill-tag-more')?.textContent || '';
                text = skills + (more ? ` ${more}` : '');
            } else if (index === 4) {
                // Education
                text = td.querySelector('.education-text')?.textContent.trim().replace(/^[^\w]+/, '') || 'Not available';
            } else if (index === 5) {
                // Experience
                text = td.querySelector('.experience-text')?.textContent.trim().replace(/^[^\w]+/, '') || 'Not available';
            } else if (index === 6) {
                // Status
                text = td.querySelector('.status-text')?.textContent.trim() || 'Unknown';
            }
            // Escape commas and quotes
            text = text.replace(/"/g, '""');
            if (text.includes(',') || text.includes('"') || text.includes('\n')) {
                text = `"${text}"`;
            }
            cols.push(text);
        });
        csv.push(cols.join(','));
    });

    // Create download
    const csvContent = csv.join('\n');
    const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
    const link = document.createElement('a');
    const url = URL.createObjectURL(blob);
    link.setAttribute('href', url);
    link.setAttribute('download', `resume_database_${new Date().toISOString().split('T')[0]}.csv`);
    link.style.visibility = 'hidden';
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
}

function initializeColumnResize() {
    const resizeButtons = document.querySelectorAll('.resize-btn');
    
    resizeButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            e.stopPropagation();
            const action = this.dataset.action;
            const th = this.closest('th');
            const colName = th.dataset.col;
            const currentWidth = parseInt(th.dataset.width);
            
            let newWidth = currentWidth;
            if (action === 'increase') {
                newWidth = Math.min(currentWidth + 2, 40); // Max 40%
            } else if (action === 'decrease') {
                newWidth = Math.max(currentWidth - 2, 5); // Min 5%
            }
            
            // Update width
            th.dataset.width = newWidth;
            th.style.width = newWidth + '%';
            th.querySelector('.col-size').textContent = newWidth + '%';
            
            // Update all cells in this column
            const colIndex = Array.from(th.parentElement.children).indexOf(th);
            const allRows = document.querySelectorAll('#resumesTable tbody tr');
            allRows.forEach(row => {
                const cell = row.children[colIndex];
                if (cell) {
                    cell.style.width = newWidth + '%';
                }
            });
            
            // Save to localStorage
            saveColumnWidths();
        });
    });
}

function saveColumnWidths() {
    const columns = {};
    document.querySelectorAll('.resizable-col').forEach(th => {
        columns[th.dataset.col] = parseInt(th.dataset.width);
    });
    localStorage.setItem('resumeTableColumnWidths', JSON.stringify(columns));
}

function loadColumnWidths() {
    const saved = localStorage.getItem('resumeTableColumnWidths');
    if (saved) {
        try {
            const columns = JSON.parse(saved);
            Object.keys(columns).forEach(colName => {
                const th = document.querySelector(`th[data-col="${colName}"]`);
                if (th) {
                    const width = columns[colName];
                    th.dataset.width = width;
                    th.style.width = width + '%';
                    th.querySelector('.col-size').textContent = width + '%';
                    
                    // Update all cells in this column
                    const colIndex = Array.from(th.parentElement.children).indexOf(th);
                    const allRows = document.querySelectorAll('#resumesTable tbody tr');
                    allRows.forEach(row => {
                        const cell = row.children[colIndex];
                        if (cell) {
                            cell.style.width = width + '%';
                        }
                    });
                }
            });
        } catch (e) {
            console.error('Error loading column widths:', e);
        }
    }
}

function initializeActions() {
    // Reset button
    const resetBtn = document.getElementById('resetBtn');
    if (resetBtn) {
        resetBtn.addEventListener('click', function() {
            if (confirm('Are you sure you want to reset? This will:\n- Move all PDFs from "scan pdf" back to "pdf" folder\n- Clear all extracted data\n\nThis action cannot be undone.')) {
                resetBtn.disabled = true;
                resetBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> <span>Resetting...</span>';
                
                fetch('/api/reset', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    }
                })
                .then(response => response.json())
                .then(data => {
                    if (data.success) {
                        alert(`Reset complete!\n${data.message}`);
                        location.reload();
                    } else {
                        alert(`Reset failed: ${data.message}`);
                        resetBtn.disabled = false;
                        resetBtn.innerHTML = '<i class="fas fa-redo"></i> <span>Reset</span>';
                    }
                })
                .catch(error => {
                    alert(`Error: ${error.message}`);
                    resetBtn.disabled = false;
                    resetBtn.innerHTML = '<i class="fas fa-redo"></i> <span>Reset</span>';
                });
            }
        });
    }
    
    // Start Analysis button
    const analyzeBtn = document.getElementById('analyzeBtn');
    if (analyzeBtn) {
        analyzeBtn.addEventListener('click', function() {
            if (confirm('Start analyzing PDFs in the "pdf" folder?\n\nThis will process all PDFs and extract data. This may take a few minutes.')) {
                analyzeBtn.disabled = true;
                analyzeBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> <span>Analyzing...</span>';
                
                // Show progress indicator
                showAnalysisProgress();
                
                fetch('/api/start-analysis', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    }
                })
                .then(response => response.json())
                .then(data => {
                    if (data.success) {
                        alert(`Analysis complete!\nProcessed ${data.processed} resume(s).`);
                        location.reload();
                    } else {
                        alert(`Analysis failed: ${data.message}`);
                        analyzeBtn.disabled = false;
                        analyzeBtn.innerHTML = '<i class="fas fa-play"></i> <span>Start Analyzing</span>';
                        hideAnalysisProgress();
                    }
                })
                .catch(error => {
                    alert(`Error: ${error.message}`);
                    analyzeBtn.disabled = false;
                    analyzeBtn.innerHTML = '<i class="fas fa-play"></i> <span>Start Analyzing</span>';
                    hideAnalysisProgress();
                });
            }
        });
    }
}

function showAnalysisProgress() {
    // Create progress overlay
    const overlay = document.createElement('div');
    overlay.id = 'analysisProgress';
    overlay.className = 'analysis-progress-overlay';
    overlay.innerHTML = `
        <div class="analysis-progress-content">
            <div class="spinner-border text-primary" role="status">
                <span class="visually-hidden">Loading...</span>
            </div>
            <h3>Analyzing Resumes...</h3>
            <p>Please wait while we process your PDFs. This may take a few minutes.</p>
        </div>
    `;
    document.body.appendChild(overlay);
}

function hideAnalysisProgress() {
    const overlay = document.getElementById('analysisProgress');
    if (overlay) {
        overlay.remove();
    }
}

function exportSimpleCSV() {
    // Export only Name and Email with duplicates removed
    window.location.href = '/api/export-csv';
}

function ensureCardsVisible() {
    // Ensure cascade items are visible even if animation doesn't complete
    const cascadeItems = document.querySelectorAll('.stats-grid-cascade .cascade-item');
    
    // Immediately check and fix visibility
    cascadeItems.forEach((item) => {
        const computedStyle = window.getComputedStyle(item);
        // If opacity is 0 or very low, make it visible
        if (parseFloat(computedStyle.opacity) < 0.1) {
            item.style.opacity = '1';
            item.style.transform = 'translateY(0)';
            item.classList.add('loaded');
        }
    });
    
    // Also set a timeout as backup after all animations should complete
    setTimeout(() => {
        cascadeItems.forEach((item) => {
            const computedStyle = window.getComputedStyle(item);
            if (parseFloat(computedStyle.opacity) < 0.1) {
                item.style.opacity = '1';
                item.style.transform = 'translateY(0)';
                item.classList.add('loaded');
            }
        });
    }, 2000); // After all animations should have completed
}

// Export functions
window.initializeCharts = initializeCharts;
window.initializeTable = initializeTable;
window.exportTable = exportTable;
window.initializeActions = initializeActions;
window.exportSimpleCSV = exportSimpleCSV;
window.ensureCardsVisible = ensureCardsVisible;
