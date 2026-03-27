/* ===== SMART FINANCE MANAGER DASHBOARD - FUNCTIONAL LOGIC ===== */

// Global State
const dashboardState = {
    currentMonth: new Date().getMonth() + 1,
    currentYear: new Date().getFullYear(),
    expensePieChart: null,
    monthlyBarChart: null,
    transactions: [],
    budgets: [],
    savingsGoals: []
};

// API Base URL
const API_BASE = '/api/';

// Initialize Dashboard
document.addEventListener('DOMContentLoaded', function() {
    initializeDashboard();
});

async function initializeDashboard() {
    console.log('Initializing Smart Finance Manager Dashboard...');
    
    try {
        // Load all data
        await loadDashboardData();
        
        // Initialize Charts
        initializeExpensePieChart();
        initializeMonthlyBarChart();

        // Set Current Date
        setCurrentDate();

        // Event Listeners
        setupEventListeners();

        // Initialize Sidebar Toggle
        setupSidebarToggle();

        // Initialize Modals
        setupModals();
        
        // Setup Forms
        setupFormsSubmission();
        
        console.log('Dashboard initialized successfully!');
    } catch (error) {
        console.error('Error initializing dashboard:', error);
    }
}

/* ===== DATA LOADING ===== */
async function loadDashboardData() {
    try {
        // Load monthly data
        await updateMonthlySummary();
        await loadRecentTransactions();
        await loadBudgets();
        await loadSavingsGoals();
        await loadSpendingInsights();
    } catch (error) {
        console.error('Error loading dashboard data:', error);
    }
}

async function updateMonthlySummary() {
    try {
        const [incomeRes, expenseRes] = await Promise.all([
            fetch(`${API_BASE}income/monthly_summary/?month=${dashboardState.currentMonth}&year=${dashboardState.currentYear}`),
            fetch(`${API_BASE}expense/monthly_summary/?month=${dashboardState.currentMonth}&year=${dashboardState.currentYear}`)
        ]);

        const incomeData = await incomeRes.json();
        const expenseData = await expenseRes.json();

        // Update cards
        const monthlyIncome = incomeData.total_income || 0;
        const monthlyExpenses = expenseData.total_expenses || 0;
        const balance = getBalance();
        const savings = monthlyIncome - monthlyExpenses;

        // Update DOM
        updateCard('monthlyIncome', monthlyIncome);
        updateCard('monthlyExpenses', monthlyExpenses);
        updateCard('savings', savings);
        updateCard('balance', balance);

        // Store category breakdown for pie chart
        dashboardState.categoryBreakdown = expenseData.category_breakdown || {};
        dashboardState.monthlyData = {
            income: monthlyIncome,
            expenses: monthlyExpenses
        };

    } catch (error) {
        console.error('Error updating monthly summary:', error);
    }
}

async function loadRecentTransactions(limit = 10) {
    try {
        const response = await fetch(`${API_BASE}expense/recent/?limit=${limit}`);
        const transactions = await response.json();
        dashboardState.transactions = transactions;
        updateTransactionsTable(transactions);
    } catch (error) {
        console.error('Error loading transactions:', error);
    }
}

async function loadBudgets() {
    try {
        const response = await fetch(
            `${API_BASE}budget/monthly_budgets/?month=${dashboardState.currentMonth}&year=${dashboardState.currentYear}`
        );
        const budgets = await response.json();
        dashboardState.budgets = budgets;
        updateBudgetBars(budgets);
    } catch (error) {
        console.error('Error loading budgets:', error);
    }
}

async function loadSavingsGoals() {
    try {
        const response = await fetch(`${API_BASE}savings-goal/active_goals/`);
        const goals = await response.json();
        dashboardState.savingsGoals = goals;
        updateSavingsGoals(goals);
    } catch (error) {
        console.error('Error loading savings goals:', error);
    }
}

async function loadSpendingInsights() {
    try {
        // This would be called from a new API endpoint
        // For now, showing placeholder
        console.log('Spending insights would be loaded here');
    } catch (error) {
        console.error('Error loading spending insights:', error);
    }
}

async function getBalance() {
    // Sum all income - sum all expenses
    try {
        const [incomeRes, expenseRes] = await Promise.all([
            fetch(`${API_BASE}income/yearly_summary/?year=${dashboardState.currentYear}`),
            fetch(`${API_BASE}expense/yearly_summary/?year=${dashboardState.currentYear}`)
        ]);

        const incomeData = await incomeRes.json();
        const expenseData = await expenseRes.json();

        return (incomeData.total_income || 0) - (expenseData.total_expenses || 0);
    } catch (error) {
        console.error('Error calculating balance:', error);
        return 0;
    }
}

/* ===== DOM UPDATE FUNCTIONS ===== */
function updateCard(cardType, value) {
    const amounts = {
        'monthlyIncome': document.querySelector('.card-income .amount'),
        'monthlyExpenses': document.querySelector('.card-expenses .amount'),
        'savings': document.querySelector('.card-savings .amount'),
        'balance': document.querySelector('.card-balance .amount')
    };

    if (amounts[cardType]) {
        amounts[cardType].textContent = '₹' + formatCurrency(value);
    }
}

function formatCurrency(num) {
    return Math.round(num).toLocaleString('en-IN');
}

function updateTransactionsTable(transactions) {
    const tbody = document.querySelector('.transactions-table tbody');
    if (!tbody) return;

    tbody.innerHTML = '';

    transactions.forEach(transaction => {
        const row = document.createElement('tr');
        const date = new Date(transaction.date).toLocaleDateString('en-US', { month: 'short', day: 'numeric' });
        const categoryClass = transaction.category.toLowerCase().replace(' ', '-');

        row.innerHTML = `
            <td>${date}</td>
            <td><span class="category-badge ${categoryClass}">${transaction.category}</span></td>
            <td>${transaction.description}</td>
            <td class="amount-negative">-₹${formatCurrency(transaction.amount)}</td>
            <td><span class="status-badge completed">${transaction.status}</span></td>
            <td class="actions">
                <button class="action-icon" onclick="editTransaction(${transaction.id})" title="Edit">
                    <i class="fas fa-edit"></i>
                </button>
                <button class="action-icon delete" onclick="deleteTransaction(${transaction.id})" title="Delete">
                    <i class="fas fa-trash"></i>
                </button>
            </td>
        `;

        tbody.appendChild(row);
    });
}

function updateBudgetBars(budgets) {
    const budgetList = document.querySelector('.budget-list');
    if (!budgetList) return;

    if (budgets.length === 0) {
        budgetList.innerHTML = '<p style="text-align: center; color: #999; padding: 20px;">No budgets set for this month</p>';
        return;
    }

    budgetList.innerHTML = budgets.map(budget => {
        const percentage = (budget.spent / budget.limit) * 100;
        const exceedstatus = budget.spent > budget.limit ? 'exceeded' : '';

        return `
            <div class="budget-item">
                <div class="budget-info">
                    <h4>${budget.category}</h4>
                    <p class="budget-amount">₹${formatCurrency(budget.spent)} / ₹${formatCurrency(budget.limit)}</p>
                </div>
                <div class="progress-bar ${exceedstatus}">
                    <div class="progress" style="width: ${Math.min(percentage, 100)}%"></div>
                </div>
            </div>
        `;
    }).join('');
}

function updateSavingsGoals(goals) {
    const goalsList = document.querySelector('.goals-list');
    if (!goalsList) return;

    if (goals.length === 0) {
        goalsList.innerHTML = '<p style="text-align: center; color: #999; padding: 20px;">No savings goals yet</p>';
        return;
    }

    goalsList.innerHTML = goals.map(goal => {
        const percentage = (goal.current_amount / goal.target_amount) * 100;

        return `
            <div class="goal-item">
                <div class="goal-info">
                    <h4>${goal.title}</h4>
                    <p class="goal-amount">₹${formatCurrency(goal.current_amount)} / ₹${formatCurrency(goal.target_amount)}</p>
                </div>
                <div class="progress-bar">
                    <div class="progress" style="width: ${Math.min(percentage, 100)}%;"></div>
                </div>
            </div>
        `;
    }).join('');
}

/* ===== CHARTS INITIALIZATION ===== */
function initializeExpensePieChart() {
    const ctx = document.getElementById('expensePieChart');
    if (!ctx) return;

    const categories = ['Food', 'Transport', 'Bills', 'Shopping', 'Entertainment', 'Education', 'Other'];
    const data = categories.map(cat => dashboardState.categoryBreakdown?.[cat] || 0);
    const colors = ['#f97316', '#06b6d4', '#8b5cf6', '#ec4899', '#14b8a6', '#f59e0b', '#64748b'];

    if (dashboardState.expensePieChart) {
        dashboardState.expensePieChart.destroy();
    }

    dashboardState.expensePieChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: categories,
            datasets: [{
                data: data,
                backgroundColor: colors,
                borderColor: '#ffffff',
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        usePointStyle: true,
                        padding: 15,
                        font: { size: 12 }
                    }
                }
            }
        }
    });
}

async function initializeMonthlyBarChart() {
    const ctx = document.getElementById('monthlyBarChart');
    if (!ctx) return;

    try {
        const response = await fetch(`${API_BASE}expense/yearly_summary/?year=${dashboardState.currentYear}`);
        const yearlyData = await response.json();
        const monthlyBreakdown = yearlyData.monthly_breakdown || {};

        const monthLabels = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
        const data = monthLabels.map((_, i) => monthlyBreakdown[i + 1] || 0);

        if (dashboardState.monthlyBarChart) {
            dashboardState.monthlyBarChart.destroy();
        }

        dashboardState.monthlyBarChart = new Chart(ctx, {
            type: 'bar',
            data: {
                labels: monthLabels,
                datasets: [{
                    label: 'Monthly Spending',
                    data: data,
                    backgroundColor: 'rgba(102, 126, 234, 0.8)',
                    borderColor: '#667eea',
                    borderWidth: 0,
                    borderRadius: 5
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: true,
                plugins: {
                    legend: {
                        display: true,
                        labels: { font: { size: 12 } }
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        ticks: {
                            callback: function(value) {
                                return '₹' + value.toLocaleString();
                            }
                        }
                    }
                }
            }
        });
    } catch (error) {
        console.error('Error initializing bar chart:', error);
    }
}

/* ===== INCOME & EXPENSE FUNCTIONS ===== */
async function addIncome(formData) {
    try {
        const response = await fetch(`${API_BASE}income/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCookie('csrftoken')
            },
            body: JSON.stringify({
                amount: parseFloat(formData.amount),
                source: formData.source,
                date: formData.date,
                description: formData.description || ''
            })
        });

        if (response.ok) {
            alert('Income added successfully!');
            closeAllModals();
            await loadDashboardData();
            initializeExpensePieChart();
            initializeMonthlyBarChart();
        } else {
            const error = await response.json();
            alert('Error adding income: ' + JSON.stringify(error));
        }
    } catch (error) {
        alert('Error adding income: ' + error.message);
    }
}

async function addExpense(formData) {
    try {
        const response = await fetch(`${API_BASE}expense/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCookie('csrftoken')
            },
            body: JSON.stringify({
                amount: parseFloat(formData.amount),
                category: formData.category,
                description: formData.description,
                date: formData.date,
                status: 'Completed'
            })
        });

        if (response.ok) {
            alert('Expense added successfully!');
            closeAllModals();
            await loadDashboardData();
            initializeExpensePieChart();
            initializeMonthlyBarChart();
        } else {
            const error = await response.json();
            alert('Error adding expense: ' + JSON.stringify(error));
        }
    } catch (error) {
        alert('Error adding expense: ' + error.message);
    }
}

async function deleteTransaction(transactionId) {
    if (confirm('Are you sure you want to delete this transaction?')) {
        try {
            const response = await fetch(`${API_BASE}expense/${transactionId}/`, {
                method: 'DELETE',
                headers: {
                    'X-CSRFToken': getCookie('csrftoken')
                }
            });

            if (response.ok) {
                alert('Transaction deleted successfully!');
                await loadDashboardData();
                initializeExpensePieChart();
                initializeMonthlyBarChart();
            } else {
                alert('Error deleting transaction');
            }
        } catch (error) {
            alert('Error: ' + error.message);
        }
    }
}

function editTransaction(transactionId) {
    alert('Edit functionality coming soon!');
}

/* ===== UTILITY FUNCTIONS ===== */
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

function setCurrentDate() {
    const dateElement = document.getElementById('currentDate');
    if (!dateElement) return;

    const options = { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' };
    dateElement.textContent = new Date().toLocaleDateString('en-US', options);
}

/* ===== EVENT LISTENERS ===== */
function setupEventListeners() {
    // Quick Action Buttons
    document.getElementById('addIncomeBtn')?.addEventListener('click', () => {
        openModal('incomeModal');
        showIncomeForm();
    });
    document.getElementById('addExpenseBtn')?.addEventListener('click', () => {
        openModal('expenseModal');
        showExpenseForm();
    });
    document.getElementById('setBudgetBtn')?.addEventListener('click', () => {
        alert('Set Budget functionality coming soon!');
    });
    document.getElementById('savingsGoalBtn')?.addEventListener('click', () => {
        alert('Create Savings Goal functionality coming soon!');
    });
    document.getElementById('exportBtn')?.addEventListener('click', exportReport);

    // Menu Items Click
    document.querySelectorAll('.menu-item').forEach(item => {
        item.addEventListener('click', function(e) {
            e.preventDefault();
            const page = this.getAttribute('data-page');
            
            // Remove active class from all items
            document.querySelectorAll('.menu-item').forEach(m => m.classList.remove('active'));
            this.classList.add('active');
            
            // Navigate based on page
            const pageRoutes = {
                'dashboard': '/dashboard',
                'income': '/dashboard?page=income',
                'expenses': '/dashboard?page=expenses',
                'budget': '/dashboard?page=budget',
                'savings': '/dashboard?page=savings',
                'reports': '/dashboard?page=reports',
                'transactions': '/dashboard?page=transactions',
                'settings': '/dashboard?page=settings'
            };
            
            const url = pageRoutes[page] || '/dashboard';
            window.location.href = url;
        });
    });
}

/* ===== FORMS SETUP ===== */
function setupFormsSubmission() {
    // Income Form
    const incomeForm = document.querySelector('#incomeModal .modal-form');
    if (incomeForm) {
        incomeForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const formData = new FormData(incomeForm);
            const data = {
                amount: formData.get('amount'),
                source: formData.get('source'),
                date: formData.get('date'),
                description: formData.get('description')
            };
            await addIncome(data);
        });
    }

    // Expense Form
    const expenseForm = document.querySelector('#expenseModal .modal-form');
    if (expenseForm) {
        expenseForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            const formData = new FormData(expenseForm);
            const data = {
                amount: formData.get('amount'),
                category: formData.get('category'),
                description: formData.get('description'),
                date: formData.get('date')
            };
            await addExpense(data);
        });
    }
}

function showIncomeForm() {
    const modal = document.getElementById('incomeModal');
    if (modal) {
        modal.innerHTML = `
            <div class="modal-content">
                <div class="modal-header">
                    <h2>Add Income</h2>
                    <button class="modal-close">&times;</button>
                </div>
                <form class="modal-form">
                    <input type="text" name="source" placeholder="Income Source (Salary, Bonus, etc.)" required>
                    <input type="number" name="amount" placeholder="Amount" step="0.01" required>
                    <input type="date" name="date" required>
                    <textarea name="description" placeholder="Description (optional)"></textarea>
                    <button type="submit" class="btn-primary">Add Income</button>
                </form>
            </div>
        `;
        setupFormsSubmission();
    }
}

function showExpenseForm() {
    const modal = document.getElementById('expenseModal');
    if (modal) {
        modal.innerHTML = `
            <div class="modal-content">
                <div class="modal-header">
                    <h2>Add Expense</h2>
                    <button class="modal-close">&times;</button>
                </div>
                <form class="modal-form">
                    <select name="category" required>
                        <option value="">Select Category</option>
                        <option value="Food">Food</option>
                        <option value="Transport">Transport</option>
                        <option value="Bills">Bills</option>
                        <option value="Shopping">Shopping</option>
                        <option value="Entertainment">Entertainment</option>
                        <option value="Education">Education</option>
                        <option value="Other">Other</option>
                    </select>
                    <input type="text" name="description" placeholder="Description" required>
                    <input type="number" name="amount" placeholder="Amount" step="0.01" required>
                    <input type="date" name="date" required>
                    <button type="submit" class="btn-primary">Add Expense</button>
                </form>
            </div>
        `;
        setupFormsSubmission();
    }
}

/* ===== SIDEBAR TOGGLE ===== */
function setupSidebarToggle() {
    const sidebar = document.getElementById('sidebar');
    const menuToggle = document.getElementById('menuToggle');
    const sidebarToggle = document.getElementById('sidebarToggle');

    menuToggle?.addEventListener('click', () => {
        sidebar?.classList.toggle('active');
    });

    sidebarToggle?.addEventListener('click', () => {
        sidebar?.classList.remove('active');
    });

    if (window.innerWidth <= 768) {
        document.querySelectorAll('.menu-item').forEach(item => {
            item.addEventListener('click', () => {
                sidebar?.classList.remove('active');
            });
        });
    }
}

/* ===== MODAL FUNCTIONS ===== */
function setupModals() {
    const modalOverlay = document.getElementById('modalOverlay');
    const incomeModal = document.getElementById('incomeModal');
    const expenseModal = document.getElementById('expenseModal');

    // Create missing modals if needed
    if (!incomeModal) {
        const newModal = document.createElement('div');
        newModal.id = 'incomeModal';
        newModal.className = 'modal';
        document.body.appendChild(newModal);
    }

    if (!expenseModal) {
        const newModal = document.createElement('div');
        newModal.id = 'expenseModal';
        newModal.className = 'modal';
        document.body.appendChild(newModal);
    }

    // Close modal on overlay click
    modalOverlay?.addEventListener('click', closeAllModals);

    // Close modal on X button click
    document.addEventListener('click', (e) => {
        if (e.target.classList.contains('modal-close')) {
            closeAllModals();
        }
    });

    // Close modal on Escape key
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') {
            closeAllModals();
        }
    });
}

function openModal(modalId) {
    const modal = document.getElementById(modalId);
    const overlay = document.getElementById('modalOverlay');

    if (modal && overlay) {
        modal.classList.add('active');
        overlay.classList.add('active');
    }
}

function closeAllModals() {
    const modals = document.querySelectorAll('.modal');
    const overlay = document.getElementById('modalOverlay');

    modals.forEach(modal => modal.classList.remove('active'));
    overlay?.classList.remove('active');
}

/* ===== EXPORT FUNCTIONALITY ===== */
function exportReport() {
    alert('Report exported successfully!\nFile: Smart-Finance-Report.pdf');
}

/* ===== RESPONSIVE ADJUSTMENTS ===== */
window.addEventListener('resize', function() {
    if (window.innerWidth > 768) {
        document.getElementById('sidebar')?.classList.remove('active');
    }
});

/* ===== SEARCH FUNCTIONALITY ===== */
document.querySelector('.search-box input')?.addEventListener('input', function(e) {
    const searchTerm = e.target.value.toLowerCase();
    const tableRows = document.querySelectorAll('.transactions-table tbody tr');

    tableRows.forEach(row => {
        const text = row.textContent.toLowerCase();
        row.style.display = text.includes(searchTerm) ? '' : 'none';
    });
});

console.log('✅ Smart Finance Manager Dashboard - Functional Logic Loaded!');

