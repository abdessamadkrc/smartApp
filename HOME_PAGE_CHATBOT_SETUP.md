# How to Connect Chatbot Button in Home Page

## Current State
You already have an "Emsi CHATBOT" button in your home_page.dart drawer (line 93)!

## Update Required

Replace this code in your `lib/screens/home_page.dart` (around line 93):

### ❌ Current Code (Doesn't navigate)
```dart
ListTile(
  leading: const Icon(Icons.home),
  title: const Text('Emsi CHATBOT'),
  onTap: () {
    // Navigate to Home Page
    Navigator.pop(context);
  },
),
```

### ✅ Updated Code (Navigates to ChatBot)
```dart
ListTile(
  leading: const Icon(Icons.chat_bubble_outline),
  title: const Text('Emsi CHATBOT'),
  subtitle: const Text('Ask questions with AI'),
  onTap: () {
    Navigator.pop(context);
    Navigator.pushNamed(context, '/chatbot');
  },
),
```

## Alternative: Add to AppBar

You can also add a quick access button to the AppBar actions:

```dart
AppBar(
  title: const Text('Home Page'),
  centerTitle: true,
  backgroundColor: Colors.teal,
  actions: [
    IconButton(
      icon: const Icon(Icons.chat_bubble_outline),
      tooltip: 'ChatBot',
      onPressed: () {
        Navigator.pushNamed(context, '/chatbot');
      },
    ),
    IconButton(
      icon: const Icon(Icons.person),
      onPressed: () {
        Navigator.push(
          context,
          MaterialPageRoute(
            builder: (context) => ProfilePage(
              name: _userName,
              email: _userEmail,
            ),
          ),
        );
      },
    ),
  ],
),
```

## Alternative: Add FAB (Floating Action Button)

Add this after the `body` property in the Scaffold:

```dart
floatingActionButton: FloatingActionButton.extended(
  onPressed: () {
    Navigator.pushNamed(context, '/chatbot');
  },
  label: const Text('ChatBot'),
  icon: const Icon(Icons.smart_toy),
  backgroundColor: Colors.teal,
),
```

## Alternative: Add to Body with Button

Replace the body section:

```dart
body: Center(
  child: Column(
    mainAxisAlignment: MainAxisAlignment.center,
    children: [
      const Text(
        'Welcome to the Home Page!',
        style: TextStyle(fontSize: 24),
      ),
      const SizedBox(height: 32),
      ElevatedButton.icon(
        onPressed: () {
          Navigator.pushNamed(context, '/chatbot');
        },
        icon: const Icon(Icons.chat_bubble),
        label: const Text('Open ChatBot'),
        style: ElevatedButton.styleFrom(
          padding: const EdgeInsets.symmetric(
            horizontal: 32,
            vertical: 16,
          ),
          backgroundColor: Colors.teal,
        ),
      ),
    ],
  ),
),
```

## Complete Updated home_page.dart

Here's the minimal change needed (just update the CHATBOT ListTile):

```dart
import 'package:flutter/material.dart';
import 'profile_page.dart';

class HomePage extends StatefulWidget {
  const HomePage({super.key});

  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  late String _userName;
  late String _userEmail;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    final args = ModalRoute.of(context)?.settings.arguments as Map<String, String>?;
    _userName = args?['name'] ?? 'User';
    _userEmail = args?['email'] ?? 'user@example.com';
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Home Page'),
        centerTitle: true,
        backgroundColor: Colors.teal,
        actions: [
          IconButton(
            icon: const Icon(Icons.person),
            onPressed: () {
              Navigator.push(
                context,
                MaterialPageRoute(
                  builder: (context) => ProfilePage(
                    name: _userName,
                    email: _userEmail,
                  ),
                ),
              );
            },
          ),
        ],
      ),
      drawer: Drawer(
        child: ListView(
          padding: EdgeInsets.zero,
          children: [
            DrawerHeader(
              decoration: const BoxDecoration(
                color: Colors.teal,
              ),
              child: Column(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  CircleAvatar(
                    radius: 40,
                    backgroundColor: Colors.teal.shade100,
                    child: Icon(
                      Icons.person,
                      size: 40,
                      color: Colors.teal,
                    ),
                  ),
                  const SizedBox(height: 10),
                  Text(
                    _userName,
                    style: const TextStyle(
                      color: Colors.white,
                      fontWeight: FontWeight.bold,
                      fontSize: 16,
                    ),
                  ),
                  Text(
                    _userEmail,
                    style: const TextStyle(
                      color: Colors.white70,
                      fontSize: 14,
                    ),
                  ),
                ],
              ),
            ),
            ListTile(
              leading: const Icon(Icons.home),
              title: const Text('Covid Tracker'),
              onTap: () {
                Navigator.pop(context);
              },
            ),
            // ✅ UPDATED: ChatBot Navigation
            ListTile(
              leading: const Icon(Icons.chat_bubble_outline),
              title: const Text('Emsi CHATBOT'),
              subtitle: const Text('Ask questions with AI'),
              onTap: () {
                Navigator.pop(context);
                Navigator.pushNamed(context, '/chatbot');
              },
            ),
            Divider(color: Colors.grey),
            ListTile(
              leading: const Icon(Icons.account_circle),
              title: const Text('Profile'),
              onTap: () {
                Navigator.pop(context);
                Navigator.push(
                  context,
                  MaterialPageRoute(
                    builder: (context) => ProfilePage(
                      name: _userName,
                      email: _userEmail,
                    ),
                  ),
                );
              },
            ),
            ListTile(
              leading: const Icon(Icons.settings),
              trailing: const Icon(Icons.arrow_forward),
              title: const Text('Settings'),
              onTap: () {
                Navigator.pop(context);
              },
            ),
            ListTile(
              leading: const Icon(Icons.logout),
              title: const Text('Logout'),
              onTap: () {
                Navigator.pop(context);
                Navigator.pushNamedAndRemoveUntil(
                  context,
                  '/login',
                  (route) => false,
                );
              },
            ),
          ],
        ),
      ),
      body: const Center(
        child: Text(
          'Welcome to the Home Page!',
          style: TextStyle(fontSize: 24),
        ),
      ),
    );
  }
}
```

## Steps to Apply

1. Open `lib/screens/home_page.dart`
2. Find the "Emsi CHATBOT" ListTile (around line 93)
3. Replace the `onTap` callback from `Navigator.pop(context);` to:
   ```dart
   onTap: () {
     Navigator.pop(context);
     Navigator.pushNamed(context, '/chatbot');
   },
   ```
4. (Optional) Change icon from `Icons.home` to `Icons.chat_bubble_outline`
5. Save the file
6. Hot reload (R key or restart with r)

## Testing

After updating:
1. Run `flutter run`
2. Click the hamburger menu (☰) on the home page
3. Tap "Emsi CHATBOT"
4. You should see the chatbot interface
5. Send a test message

## Common Issues

**Issue**: Button doesn't navigate
- **Solution**: Make sure you're using `Navigator.pushNamed(context, '/chatbot')`
- Check that '/chatbot' route is added to main.dart routes ✓ (Already done!)

**Issue**: Chatbot page shows blank
- **Solution**: Make sure Flask backend is running on port 5000
- Check API_URL in chatbot_page.dart

**Issue**: "No route named '/chatbot'"
- **Solution**: Verify main.dart has the route added (Already done!)
- Hot restart the app instead of hot reload

---

**Recommendation**: Use the first option (updating the existing drawer ListTile) since you already have it in place!
