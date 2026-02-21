//global variables
let currentUser = 1;





//page management
function showPage(pageId, button) {
    console.log('Showing page:', pageId);
    document.querySelectorAll('nav button').forEach(btn => {
        btn.classList.remove('active');//remove active class from all buttons
    });
    if(button) button.classList.add('active'); //add active class to clicked button
    document.querySelectorAll('.page').forEach(page => {
        page.classList.remove('active-page');//hide all pages
    });
    document.getElementById(pageId).classList.add('active-page'); //show selected page

    //show selected page
    const targetPage = document.getElementById(pageId);
        if (targetPage) {
            targetPage.classList.add('active-page');
            // Load data when switching to specific pages
            switch(pageId) {
                case 'clothing':
                    fetchClothes();
                    break;
                case 'wardrobe':
                    fetchWardrobe();
                    break;
                case 'outfits':
                    fetchSavedOutfits();
                    break;
                case 'users-section':
                    fetchUsers();
                    break;
            }
        } else {
            console.error('Page not found:', pageId);
        }
}

//login management function
async function loadUsersForLogin() {
    try {
        const response = await fetch('/users');
        if (!response.ok) throw new Error('Failed to fetch users');

        allUsers = await response.json();
        const userSelect = document.getElementById('userSelect');

        userSelect.innerHTML = '<option value="">Select User</option>';
        allUsers.forEach(user => {
            userSelect.innerHTML += `<option value="${user.userId}">${user.userName}</option>`;
        });
    } catch (error) {
        console.error('Error loading users for login:', error);
    }
}

function loginUser() {
    const userSelect = document.getElementById('userSelect');
    const selectedUserId = userSelect.value;

    if (!selectedUserId) {
        alert('Please select a user to login');
        return;
    }

    const selectedUser = allUsers.find(user => user.userId == selectedUserId);
    if (selectedUser) {
        currentUser = selectedUser.userId;
        currentUserName = selectedUser.userName;
        isLoggedIn = true;

        document.getElementById('logged-in-section').style.display = 'block';
        document.getElementById('current-user-name').textContent = currentUserName;
        document.getElementById('login-section').style.display = 'none';

        alert(`Welcome back, ${currentUserName}!`);
    }
}

function logoutUser() {
    currentUser = null;
    currentUserName = '';
    isLoggedIn = false;

    // Update UI
    document.getElementById('login-section').style.display = 'block';
    document.getElementById('logged-in-section').style.display = 'none';
    document.getElementById('userSelect').value = '';

    // Clear wardrobe if currently viewing
    const wardrobeList = document.getElementById('wardrobe-list');
    if (wardrobeList) {
        wardrobeList.innerHTML = '<div class="account-required">Please login to view your wardrobe.</div>';
    }

    alert('You have been logged out.');
}

function showCreateAccount() {
    document.getElementById('users-list-container').style.display = 'block';
    document.getElementById('toggle-users-btn').textContent = 'Hide Users';
    document.querySelector('#users-section .user-forms').scrollIntoView();
    showPage('users-section', document.querySelector('nav button:nth-child(5)'));
    alert('Fill out the form below to create a new account!');
}

//toggle user list
function toggleUserList() {
    const usersList = document.getElementById('users-list-container');
    const toggleBtn = document.getElementById('toggle-users-btn');

    if (usersList.style.display === 'none') {
        usersList.style.display = 'block';
        toggleBtn.textContent = 'Hide Users';
        fetchUsers(); // Refresh the list when showing
    } else {
        usersList.style.display = 'none';
        toggleBtn.textContent = 'Show Users';
    }
}







//fetch and display users
async function fetchUsers() {
    try {
        const response = await fetch('/users');
        if (!response.ok) throw new Error('Failed to fetch users');

        const users = await response.json();
        const list = document.getElementById('users-list');

        if (users.length === 0) {
            list.innerHTML = '<div class="loading">No users found. Add some users!</div>';
            return;
        }

        list.innerHTML = users.map(user => `
            <div class="user-card">
                <h3>${user.userName}</h3>
                <p>Email: ${user.userEmail || 'N/A'}</p>
                <p>Gender: ${user.gender  || 'N/A'}</p>
                <p>Birth Date: ${user.birthDate  || 'N/A'}</p>
                <button onclick="deleteUser(${user.userId})">Delete</button>
            </div>
        `).join('');
    } catch (error) {
        console.error('Error fetching users:', error);
        document.getElementById('users-list').innerHTML =
            '<div class="error">Error loading users: ' + error.message + '</div>';
    }
}


//add user
async function addUser() {
    const userData = {
        userName: document.getElementById('userName').value,
        userEmail: document.getElementById('userEmail').value,
        birthDate: document.getElementById('birthDate').value,
        gender: document.getElementById('gender').value
    };
    // Validate required fields
    if (!userData.userName || !userData.userEmail || !userData.birthDate || !userData.gender) {
        alert("All fields are required!");
        return;
    }

    try {
        const response = await fetch('/users', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify(userData)
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Failed to add user');
        }

        // Clear form
        document.getElementById('userName').value = '';
        document.getElementById('userEmail').value = '';
        document.getElementById('birthDate').value = '';
        document.getElementById('gender').value = '';

        // Refresh users list
        await fetchUsers();
        await loadUsersForLogin();
        alert('User added successfully! You can now login with this account.');
    } catch (error) {
        console.error('Error adding user:', error);
        alert("Error: " + error.message);
    }
}

//Delete user
async function deleteUser(userId) {
    if (!confirm('Are you sure you want to delete this user?')) return;

    try {
        const response = await fetch(`/users/${userId}`, {
            method: 'DELETE'
        });

        if (!response.ok) throw new Error('Failed to delete user');
        if (currentUser == userId) {
            logoutUser();
        }

        await fetchUsers();
        await loadUsersForLogin();
        alert('User deleted successfully!');
    } catch (error) {
        console.error('Error deleting user:', error);
        alert('Error deleting user: ' + error.message);
    }
}








//fetch clothes from backend and display
document.addEventListener('DOMContentLoaded', () => {
    fetchClothes(); //calls function fetchClothes from html file
});

//fetch clothes from backend
async function fetchClothes() {
    try {
        const response = await fetch('/clothes');
        if (!response.ok) throw new Error('Failed to fetch clothes');

        const clothes = await response.json();
        const list = document.getElementById('clothing-list');

        if (clothes.length === 0) {
            list.innerHTML = '<div class="loading">No clothing items found.</div>';
            return;
        }

        list.innerHTML = clothes.map(item => `
            <div class="clothing-card">
                <h3>${item.clothingName}</h3>
                <p>Category: ${item.category}</p>
                <p>Sub Category: ${item.subCategory || 'N/A'}</p>
                <p>Color: ${item.color}</p>
                <p>Brand: ${item.brand || 'N/A'}</p>
                <button onclick="deleteClothing(${item.clothingId})">Delete</button>
            </div>
        `).join('');
    } catch (error) {
        console.error('Error fetching clothes:', error);
        document.getElementById('clothing-list').innerHTML =
            '<div class="error">Error loading clothing: ' + error.message + '</div>';
    }
}

//delete clothing
async function deleteClothing(id) {
    if (!confirm('Delete this item?')) return;

    try {
        const response = await fetch(`/clothes/${id}`, { method: 'DELETE' });
        if (!response.ok) throw new Error('Failed to delete clothing');

        await fetchClothes();
        alert('Clothing item deleted!');
    } catch (error) {
        console.error('Error deleting clothing:', error);
        alert('Error deleting clothing: ' + error.message);
    }
}

//add to wardrobe
async function addToWardrobe(clothingId) {
    if (!isLoggedIn) {
        alert('Please login to add items to your wardrobe!');
        return;
    }

    try {
        const response = await fetch('/wardrobe', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ userId: currentUser, clothingId })
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Failed to add to wardrobe');
        }

        alert('Item added to your wardrobe!');
    } catch (error) {
        console.error('Error adding to wardrobe:', error);
        alert('Error adding to wardrobe: ' + error.message);
    }
}










//generate outfit (picking one outfit)
async function generateOutfit() {
    const display = document.getElementById('outfit-display');
    display.innerHTML = '<div class="loading">Generating your perfect outfit...</div>';

    try {
        const response = await fetch('/generate-outfit', { method: 'POST' });
        if (!response.ok) throw new Error('Oops! Could not generate outfit');

        const outfit = await response.json();

        display.innerHTML = `
            <h3>Generated Outfit (#${outfit.outfit_id})</h3>
            <div class="outfit-grid">
                ${Object.entries(outfit.items).map(([category, item]) => `
                    <div class="outfit-item">
                        <h4>${category}</h4>
                        <p><strong>${item.clothingName}</strong></p>
                        <p>Color: ${item.color}</p>
                        <p>Brand: ${item.brand || 'N/A'}</p>
                    </div>
                `).join('')}
            </div>
            <button onclick="saveOutfit(${outfit.outfit_id})">Save This Outfit</button>
        `;
    } catch (error) {
        console.error('Oops, an error occurred while generating outfit:', error);
        display.innerHTML = '<div class="error">Error generating outfit: ' + error.message + '</div>';
    }
}

//save outfits
async function saveOutfit(outfitId) {
    try {
        const response = await fetch(`/outfit/${outfitId}`);
        if (!response.ok) throw new Error('Could not fetch outfit items');
        const items = await response.json();

        for(const item of items) {
            await fetch('/wardrobe', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    userId: currentUser,
                    clothingId: item.clothingId
                })
            });
        }

        alert('Outfit saved to wardrobe successfully!');
        await fetchWardrobe();
    } catch (error) {
        console.error('Error saving outfit:', error);
        alert('Error saving outfit: ' + error.message);
    }
}

//saved outfits
async function fetchSavedOutfits() {
    try {
        const response = await fetch('/outfits');
        if (!response.ok) throw new Error('Failed to fetch outfits');

        const outfits = await response.json();
        const container = document.getElementById('outfits-list');

        if (outfits.length === 0) {
            container.innerHTML = '<div class="loading">No saved outfits yet. Generate some!</div>';
            return;
        }

        container.innerHTML = outfits.map(outfit => `
            <div class="outfit-card">
                <h3>${outfit.outfitName || 'Outfit #' + outfit.outfitNo}</h3>
                <p>Style: ${outfit.style || 'N/A'}</p>
                <p>Season: ${outfit.season || 'N/A'}</p>
                <p>Created: ${outfit.created_date || 'N/A'}</p>
                <button onclick="viewOutfit(${outfit.outfitNo})">View Details</button>
                <button onclick="deleteOutfit(${outfit.outfitNo})">Delete</button>
            </div>  
        `).join('');
    } catch (error) {
        console.error('Error fetching outfits:', error);
        document.getElementById('outfits-list').innerHTML =
            '<div class="error">Error loading outfits: ' + error.message + '</div>';
    }
}

//view outfit
async function viewOutfit(outfitNo) {
    try {
        const response = await fetch(`/outfit/${outfitNo}`);
        if (!response.ok) throw new Error('Failed to fetch outfit details');

        const items = await response.json();

        // Create a modal or update display area with outfit details
        const display = document.getElementById('outfit-display');
        display.innerHTML = `
            <h3>Outfit Details</h3>
            <div class="outfit-grid">
                ${items.map(item => `
                    <div class="outfit-item">
                        <h4>${item.category}</h4>
                        <p><strong>${item.clothingName}</strong></p>
                        <p>Sub-Category: ${item.subCategory || 'N/A'}</p>
                        <p>Color: ${item.color}</p>
                        <p>Brand: ${item.brand || 'N/A'}</p>
                    </div>
                `).join('')}
            </div>
        `;
    } catch (error) {
        console.error('Error viewing outfit:', error);
        alert('Error viewing outfit: ' + error.message);
    }
}

//delete outfit
async function deleteOutfit(outfitNo) {
    if (!confirm('Delete this outfit?')) return;

    try {
        const response = await fetch(`/outfits/${outfitNo}`, { method: 'DELETE' });
        if (!response.ok) throw new Error('Failed to delete outfit');

        await fetchSavedOutfits();
        alert('Outfit deleted!');
    } catch (error) {
        console.error('Error deleting outfit:', error);
        alert('Error deleting outfit: ' + error.message);
    }
}




// Wardrobe Management
async function fetchWardrobe() {
    if (!isLoggedIn) {
        document.getElementById('wardrobe-list').innerHTML =
            '<div class="account-required">Please login to view your wardrobe.</div>';
        return;
    }
    try {
        const response = await fetch(`/wardrobe/${currentUser}`);
        if (!response.ok) throw new Error('Failed to fetch wardrobe');

        const wardrobe = await response.json();
        const list = document.getElementById('wardrobe-list');

        if (wardrobe.length === 0) {
            list.innerHTML = '<div class="loading">Your wardrobe is empty.</div>';
            return;
        }

        list.innerHTML = wardrobe.map(item => `
            <div class="clothing-card">
                <h3>${item.clothingName}</h3>
                <p>Category: ${item.category}</p>
                <p>Color: ${item.color}</p>
                <button onclick="removeFromWardrobe(${item.clothingId})">Remove</button>
            </div>
        `).join('');
    } catch (error) {
        console.error('Error fetching wardrobe:', error);
        document.getElementById('wardrobe-list').innerHTML =
            '<div class="error">Error loading wardrobe: ' + error.message + '</div>';
    }
}

//delete wardrobe
async function removeFromWardrobe(clothingId) {
    if (!isLoggedIn) {
        alert('Please login to manage your wardrobe!');
        return;
    }
    if (!confirm('Remove from wardrobe?')) return;

    try {
        const response = await fetch('/wardrobe', {
            method: 'DELETE',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ userId: currentUser, clothingId })
        });

        if (!response.ok) throw new Error('Failed to remove from wardrobe');

        await fetchWardrobe();
        alert('Item removed from wardrobe!');
    } catch (error) {
        console.error('Error removing from wardrobe:', error);
        alert('Error removing from wardrobe: ' + error.message);
    }
}




//initial page load
document.addEventListener('DOMContentLoaded', function() {
    console.log('App initializing...');
    showPage('home', document.querySelector('nav button:first-child'));

    loadUsersForLogin();

    fetchUsers();
    fetchClothes();
    fetchSavedOutfits();

    updateHomeLoginButton();

    const usersList = document.getElementById('users-list-container');
    if (usersList) {
        usersList.style.display = 'none';
    }
});