// public/firebase_config.js

import { initializeApp } from "https://www.gstatic.com/firebasejs/9.22.2/firebase-app.js";
import {
  getFirestore,
  serverTimestamp,
} from "https://www.gstatic.com/firebasejs/9.22.2/firebase-firestore.js";

// Your actual Firebase config
const firebaseConfig = {
  apiKey: "AIzaSyCXqYFSWnGIRdCswjYchRgkcaljLvxPWgg",
  authDomain: "iot-attendance-system-23065.firebaseapp.com",
  projectId: "iot-attendance-system-23065",
  storageBucket: "iot-attendance-system-23065.firebasestorage.app",
  messagingSenderId: "82742935330",
  appId: "1:82742935330:web:3a1cd82fb61fbb90196f7b",
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);
const db = getFirestore(app);
const timestamp = () => serverTimestamp();

export { db, timestamp };
