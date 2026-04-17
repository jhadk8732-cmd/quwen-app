# SNPS School Portal - Requirement Analysis & Technical Specification

## 1. Project Overview

**SNPS** is a comprehensive dynamic school management portal designed for students (Class 1-10), parents, teachers, and administrators. The platform combines a public-facing informational website with secure role-based dashboards for internal operations.

### Target Audience
- **Students (Class 1-10):** Access homework, attendance, results, and admit cards
- **Parents:** Monitor child's progress, pay fees, view attendance
- **Teachers:** Upload assignments, mark attendance, enter results
- **Administrators:** Manage users, admissions, news, and fee records

---

## 2. Recommended Tech Stack

### Frontend
- **React.js 18+** with Vite (fast development, excellent ecosystem)
- **Tailwind CSS** (mobile-first responsive design)
- **React Router DOM** (client-side routing)
- **Axios** (API communication)
- **React Hook Form + Zod** (form validation)
- **Recharts** (data visualization for dashboards)

### Backend
- **Node.js** with **Express.js** (scalable, non-blocking I/O)
- **MongoDB** with **Mongoose** (flexible schema for diverse data)
- **JWT** (secure authentication)
- **Bcrypt.js** (password hashing)
- **Multer** (file uploads for homework, photos)
- **Nodemailer** (email notifications)

### Additional Tools
- **Cloudinary** (image/video storage for gallery, faculty photos)
- **Stripe/Razorpay** (fee payment integration)
- **Helmet.js** (security headers)
- **Express Rate Limit** (DDoS protection)

### Why This Stack?
- **Scalability:** Handles growing user base efficiently
- **Security:** Built-in middleware for authentication and data protection
- **Maintainability:** Clear separation of concerns, extensive documentation
- **Performance:** Fast rendering with React, efficient database queries
- **Cost-Effective:** Open-source with generous free tiers for hosting

---

## 3. Project Structure

```
snps-school-portal/
├── client/                     # React Frontend
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── assets/            # Images, fonts, icons
│   │   ├── components/        # Reusable UI components
│   │   │   ├── Navbar.jsx
│   │   │   ├── Footer.jsx
│   │   │   ├── Hero.jsx
│   │   │   ├── NewsTicker.jsx
│   │   │   ├── AdmissionForm.jsx
│   │   │   ├── ContactForm.jsx
│   │   │   ├── FeeTable.jsx
│   │   │   ├── FacultyCard.jsx
│   │   │   ├── GalleryGrid.jsx
│   │   │   └── ProtectedRoute.jsx
│   │   ├── dashboard/         # Role-specific dashboards
│   │   │   ├── StudentDashboard.jsx
│   │   │   ├── TeacherDashboard.jsx
│   │   │   └── AdminDashboard.jsx
│   │   ├── hooks/             # Custom React hooks
│   │   │   ├── useAuth.js
│   │   │   └── useFetch.js
│   │   ├── pages/             # Page components
│   │   │   ├── Home.jsx
│   │   │   ├── About.jsx
│   │   │   ├── Faculty.jsx
│   │   │   ├── Gallery.jsx
│   │   │   ├── FeeStructure.jsx
│   │   │   ├── Contact.jsx
│   │   │   ├── Admission.jsx
│   │   │   ├── Login.jsx
│   │   │   └── Signup.jsx
│   │   ├── utils/             # Helper functions
│   │   │   ├── api.js
│   │   │   └── validators.js
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── package.json
│   ├── tailwind.config.js
│   └── vite.config.js
│
├── server/                    # Node.js Backend
│   ├── src/
│   │   ├── config/           # Database & environment config
│   │   │   └── db.js
│   │   ├── controllers/      # Business logic
│   │   │   ├── authController.js
│   │   │   ├── admissionController.js
│   │   │   ├── studentController.js
│   │   │   ├── teacherController.js
│   │   │   ├── adminController.js
│   │   │   └── feeController.js
│   │   ├── middleware/       # Auth, validation, error handling
│   │   │   ├── auth.js
│   │   │   ├── roleCheck.js
│   │   │   └── errorHandler.js
│   │   ├── models/           # Mongoose schemas
│   │   │   ├── User.js
│   │   │   ├── Student.js
│   │   │   ├── Teacher.js
│   │   │   ├── Class.js
│   │   │   ├── Subject.js
│   │   │   ├── Attendance.js
│   │   │   ├── Result.js
│   │   │   ├── Fee.js
│   │   │   ├── Admission.js
│   │   │   ├── Homework.js
│   │   │   └── News.js
│   │   ├── routes/           # API endpoints
│   │   │   ├── auth.js
│   │   │   ├── admissions.js
│   │   │   ├── students.js
│   │   │   ├── teachers.js
│   │   │   ├── admin.js
│   │   │   └── fees.js
│   │   └── app.js
│   ├── uploads/              # Local file storage (dev only)
│   ├── .env
│   ├── package.json
│   └── server.js
│
├── docs/                     # Documentation
│   ├── API.md
│   ├── DATABASE.md
│   └── SECURITY.md
│
└── README.md
```

---

## 4. Database Schema (MongoDB/Mongoose)

### Users Collection (Base Authentication)
```javascript
{
  _id: ObjectId,
  email: String (unique, required),
  password: String (hashed, required),
  role: Enum ['admin', 'teacher', 'student', 'parent'] (required),
  isActive: Boolean (default: true),
  createdAt: Date,
  updatedAt: Date
}
```

### Students Collection
```javascript
{
  _id: ObjectId,
  userId: ObjectId (ref: 'User'),
  firstName: String (required),
  lastName: String (required),
  dateOfBirth: Date (required),
  gender: Enum ['male', 'female', 'other'],
  class: ObjectId (ref: 'Class', required),
  section: String,
  rollNumber: String,
  admissionNumber: String (unique),
  parentDetails: {
    fatherName: String,
    motherName: String,
    phone: String,
    email: String,
    address: String
  },
  previousSchool: {
    name: String,
    yearPassed: Number
  },
  photoUrl: String,
  enrollmentDate: Date,
  status: Enum ['active', 'inactive', 'graduated']
}
```

### Teachers Collection
```javascript
{
  _id: ObjectId,
  userId: ObjectId (ref: 'User'),
  firstName: String (required),
  lastName: String (required),
  qualification: String,
  experience: Number,
  subjectSpecialization: [String],
  classesAssigned: [ObjectId] (ref: 'Class'),
  phone: String,
  email: String,
  photoUrl: String,
  joiningDate: Date,
  status: Enum ['active', 'inactive']
}
```

### Classes Collection
```javascript
{
  _id: ObjectId,
  className: String (e.g., "Class 1", "Class 10") (required),
  sections: [String] (e.g., ["A", "B", "C"]),
  classTeacher: ObjectId (ref: 'Teacher'),
  subjects: [ObjectId] (ref: 'Subject'),
  academicYear: String (e.g., "2024-2025")
}
```

### Subjects Collection
```javascript
{
  _id: ObjectId,
  subjectName: String (required),
  subjectCode: String (unique),
  class: ObjectId (ref: 'Class'),
  teacher: ObjectId (ref: 'Teacher')
}
```

### Attendance Collection
```javascript
{
  _id: ObjectId,
  student: ObjectId (ref: 'Student', required),
  date: Date (required),
  status: Enum ['present', 'absent', 'late', 'excused'] (required),
  markedBy: ObjectId (ref: 'Teacher'),
  remarks: String
}
```

### Results Collection
```javascript
{
  _id: ObjectId,
  student: ObjectId (ref: 'Student', required),
  examType: Enum ['unit_test', 'half_yearly', 'annual'] (required),
  academicYear: String,
  marks: [{
    subject: ObjectId (ref: 'Subject'),
    marksObtained: Number,
    totalMarks: Number,
    grade: String
  }],
  totalMarksObtained: Number,
  percentage: Number,
  grade: String,
  published: Boolean (default: false),
  publishedDate: Date
}
```

### Fees Collection
```javascript
{
  _id: ObjectId,
  student: ObjectId (ref: 'Student', required),
  academicYear: String,
  feeStructure: {
    tuitionFee: Number,
    transportFee: Number,
    libraryFee: Number,
    sportsFee: Number,
    miscellaneousFee: Number,
    totalAmount: Number
  },
  payments: [{
    amount: Number,
    paymentDate: Date,
    paymentMethod: Enum ['cash', 'card', 'upi', 'online'],
    transactionId: String,
    status: Enum ['pending', 'completed', 'failed']
  }],
  totalPaid: Number,
  balanceAmount: Number,
  dueDate: Date,
  status: Enum ['paid', 'partial', 'overdue']
}
```

### Admissions Collection
```javascript
{
  _id: ObjectId,
  applicantName: String (required),
  dateOfBirth: Date (required),
  gender: String,
  applyingForClass: String (required),
  parentDetails: {
    fatherName: String,
    motherName: String,
    phone: String (required),
    email: String,
    address: String
  },
  previousSchoolInfo: {
    schoolName: String,
    yearPassed: Number,
    marksPercentage: Number
  },
  documents: [String], // URLs to uploaded documents
  status: Enum ['pending', 'approved', 'rejected'],
  submittedAt: Date,
  reviewedBy: ObjectId (ref: 'Admin'),
  reviewDate: Date,
  remarks: String
}
```

### Homework Collection
```javascript
{
  _id: ObjectId,
  class: ObjectId (ref: 'Class', required),
  subject: ObjectId (ref: 'Subject'),
  teacher: ObjectId (ref: 'Teacher'),
  title: String (required),
  description: String,
  attachmentUrl: String,
  assignedDate: Date,
  dueDate: Date,
  status: Enum ['active', 'expired']
}
```

### News Collection
```javascript
{
  _id: ObjectId,
  title: String (required),
  content: String,
  category: Enum ['announcement', 'event', 'achievement', 'holiday'],
  imageUrl: String,
  publishedDate: Date,
  expiryDate: Date,
  isActive: Boolean (default: true),
  createdBy: ObjectId (ref: 'Admin')
}
```

---

## 5. Key Code Snippets

### 5.1 Responsive Navigation Bar Component (React + Tailwind)

```jsx
// client/src/components/Navbar.jsx
import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../hooks/useAuth';

const Navbar = () => {
  const [isOpen, setIsOpen] = useState(false);
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const navLinks = [
    { name: 'Home', path: '/' },
    { name: 'About Us', path: '/about' },
    { name: 'Faculty', path: '/faculty' },
    { name: 'Gallery', path: '/gallery' },
    { name: 'Fee Structure', path: '/fees' },
    { name: 'Contact', path: '/contact' },
    { name: 'Admission', path: '/admission' },
  ];

  const handleLogout = () => {
    logout();
    navigate('/');
    setIsOpen(false);
  };

  return (
    <nav className="bg-blue-800 text-white shadow-lg sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-16">
          {/* Logo */}
          <div className="flex items-center">
            <Link to="/" className="flex items-center space-x-2">
              <span className="text-2xl font-bold text-yellow-400">SNPS</span>
              <span className="hidden sm:inline text-sm opacity-80">School Portal</span>
            </Link>
          </div>

          {/* Desktop Menu */}
          <div className="hidden md:flex items-center space-x-6">
            {navLinks.map((link) => (
              <Link
                key={link.name}
                to={link.path}
                className="hover:text-yellow-400 transition-colors duration-200 font-medium"
              >
                {link.name}
              </Link>
            ))}

            {user ? (
              <div className="flex items-center space-x-4">
                <Link
                  to={`/dashboard/${user.role}`}
                  className="bg-yellow-500 hover:bg-yellow-600 text-blue-900 px-4 py-2 rounded-lg font-semibold transition-colors"
                >
                  Dashboard
                </Link>
                <button
                  onClick={handleLogout}
                  className="bg-red-500 hover:bg-red-600 px-4 py-2 rounded-lg font-medium transition-colors"
                >
                  Logout
                </button>
              </div>
            ) : (
              <Link
                to="/login"
                className="bg-yellow-500 hover:bg-yellow-600 text-blue-900 px-4 py-2 rounded-lg font-semibold transition-colors"
              >
                Login
              </Link>
            )}
          </div>

          {/* Mobile Menu Button */}
          <div className="md:hidden flex items-center">
            <button
              onClick={() => setIsOpen(!isOpen)}
              className="text-white hover:text-yellow-400 focus:outline-none"
              aria-label="Toggle menu"
            >
              <svg className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                {isOpen ? (
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
                ) : (
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6h16M4 12h16M4 18h16" />
                )}
              </svg>
            </button>
          </div>
        </div>
      </div>

      {/* Mobile Menu */}
      {isOpen && (
        <div className="md:hidden bg-blue-900 border-t border-blue-700">
          <div className="px-4 py-4 space-y-3">
            {navLinks.map((link) => (
              <Link
                key={link.name}
                to={link.path}
                onClick={() => setIsOpen(false)}
                className="block hover:text-yellow-400 transition-colors font-medium"
              >
                {link.name}
              </Link>
            ))}

            {user ? (
              <>
                <Link
                  to={`/dashboard/${user.role}`}
                  onClick={() => setIsOpen(false)}
                  className="block bg-yellow-500 hover:bg-yellow-600 text-blue-900 px-4 py-2 rounded-lg font-semibold text-center"
                >
                  Dashboard
                </Link>
                <button
                  onClick={handleLogout}
                  className="w-full bg-red-500 hover:bg-red-600 px-4 py-2 rounded-lg font-medium"
                >
                  Logout
                </button>
              </>
            ) : (
              <Link
                to="/login"
                onClick={() => setIsOpen(false)}
                className="block bg-yellow-500 hover:bg-yellow-600 text-blue-900 px-4 py-2 rounded-lg font-semibold text-center"
              >
                Login
              </Link>
            )}
          </div>
        </div>
      )}
    </nav>
  );
};

export default Navbar;
```

### 5.2 Admission Form Component with Validation (React Hook Form + Zod)

```jsx
// client/src/components/AdmissionForm.jsx
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import * as z from 'zod';
import axios from 'axios';
import { useState } from 'react';

const admissionSchema = z.object({
  applicantName: z.string().min(2, 'Full name is required'),
  dateOfBirth: z.string().refine((val) => !isNaN(Date.parse(val)), 'Valid date required'),
  gender: z.enum(['male', 'female', 'other'], { errorMap: () => ({ message: 'Select gender' }) }),
  applyingForClass: z.string().min(1, 'Select a class'),
  fatherName: z.string().min(2, 'Father\'s name required'),
  motherName: z.string().min(2, 'Mother\'s name required'),
  phone: z.string().regex(/^[0-9]{10}$/, 'Valid 10-digit phone number required'),
  email: z.string().email('Valid email required').optional(),
  address: z.string().min(10, 'Complete address required'),
  previousSchoolName: z.string().optional(),
  yearPassed: z.string().optional(),
  marksPercentage: z.string().optional(),
});

const AdmissionForm = () => {
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [submitStatus, setSubmitStatus] = useState(null);

  const {
    register,
    handleSubmit,
    formState: { errors },
    reset,
  } = useForm({
    resolver: zodResolver(admissionSchema),
  });

  const onSubmit = async (data) => {
    setIsSubmitting(true);
    setSubmitStatus(null);

    try {
      const response = await axios.post('/api/admissions', data);
      setSubmitStatus({ type: 'success', message: 'Application submitted successfully! We will contact you soon.' });
      reset();
    } catch (error) {
      setSubmitStatus({
        type: 'error',
        message: error.response?.data?.message || 'Submission failed. Please try again.',
      });
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="max-w-4xl mx-auto p-6 bg-white rounded-xl shadow-lg">
      <h2 className="text-3xl font-bold text-blue-800 mb-6 text-center">Online Admission Form</h2>

      {submitStatus && (
        <div className={`p-4 mb-6 rounded-lg ${
          submitStatus.type === 'success' ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'
        }`}>
          {submitStatus.message}
        </div>
      )}

      <form onSubmit={handleSubmit(onSubmit)} className="space-y-6">
        {/* Student Information */}
        <div className="bg-blue-50 p-4 rounded-lg">
          <h3 className="text-xl font-semibold text-blue-700 mb-4">Student Information</h3>
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Full Name *</label>
              <input
                {...register('applicantName')}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                placeholder="Enter student's full name"
              />
              {errors.applicantName && (
                <p className="text-red-500 text-sm mt-1">{errors.applicantName.message}</p>
              )}
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Date of Birth *</label>
              <input
                type="date"
                {...register('dateOfBirth')}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              />
              {errors.dateOfBirth && (
                <p className="text-red-500 text-sm mt-1">{errors.dateOfBirth.message}</p>
              )}
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Gender *</label>
              <select
                {...register('gender')}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              >
                <option value="">Select Gender</option>
                <option value="male">Male</option>
                <option value="female">Female</option>
                <option value="other">Other</option>
              </select>
              {errors.gender && (
                <p className="text-red-500 text-sm mt-1">{errors.gender.message}</p>
              )}
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Applying For Class *</label>
              <select
                {...register('applyingForClass')}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              >
                <option value="">Select Class</option>
                {[...Array(10)].map((_, i) => (
                  <option key={i} value={`Class ${i + 1}`}>Class {i + 1}</option>
                ))}
              </select>
              {errors.applyingForClass && (
                <p className="text-red-500 text-sm mt-1">{errors.applyingForClass.message}</p>
              )}
            </div>
          </div>
        </div>

        {/* Parent Information */}
        <div className="bg-green-50 p-4 rounded-lg">
          <h3 className="text-xl font-semibold text-green-700 mb-4">Parent/Guardian Information</h3>
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Father's Name *</label>
              <input
                {...register('fatherName')}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent"
                placeholder="Father's full name"
              />
              {errors.fatherName && (
                <p className="text-red-500 text-sm mt-1">{errors.fatherName.message}</p>
              )}
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Mother's Name *</label>
              <input
                {...register('motherName')}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent"
                placeholder="Mother's full name"
              />
              {errors.motherName && (
                <p className="text-red-500 text-sm mt-1">{errors.motherName.message}</p>
              )}
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Phone Number *</label>
              <input
                {...register('phone')}
                type="tel"
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent"
                placeholder="10-digit mobile number"
              />
              {errors.phone && (
                <p className="text-red-500 text-sm mt-1">{errors.phone.message}</p>
              )}
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Email Address</label>
              <input
                {...register('email')}
                type="email"
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent"
                placeholder="parent@example.com"
              />
              {errors.email && (
                <p className="text-red-500 text-sm mt-1">{errors.email.message}</p>
              )}
            </div>

            <div className="md:col-span-2">
              <label className="block text-sm font-medium text-gray-700 mb-1">Residential Address *</label>
              <textarea
                {...register('address')}
                rows="3"
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 focus:border-transparent"
                placeholder="Complete postal address"
              />
              {errors.address && (
                <p className="text-red-500 text-sm mt-1">{errors.address.message}</p>
              )}
            </div>
          </div>
        </div>

        {/* Previous School Information */}
        <div className="bg-yellow-50 p-4 rounded-lg">
          <h3 className="text-xl font-semibold text-yellow-700 mb-4">Previous School Details (if applicable)</h3>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">School Name</label>
              <input
                {...register('previousSchoolName')}
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-yellow-500 focus:border-transparent"
                placeholder="Previous school name"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Year Passed</label>
              <input
                {...register('yearPassed')}
                type="number"
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-yellow-500 focus:border-transparent"
                placeholder="YYYY"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">Marks Percentage</label>
              <input
                {...register('marksPercentage')}
                type="number"
                step="0.01"
                className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-yellow-500 focus:border-transparent"
                placeholder="%"
              />
            </div>
          </div>
        </div>

        {/* Submit Button */}
        <div className="pt-4">
          <button
            type="submit"
            disabled={isSubmitting}
            className={`w-full py-3 px-6 rounded-lg font-semibold text-lg transition-all ${
              isSubmitting
                ? 'bg-gray-400 cursor-not-allowed'
                : 'bg-blue-600 hover:bg-blue-700 text-white shadow-lg hover:shadow-xl'
            }`}
          >
            {isSubmitting ? 'Submitting...' : 'Submit Application'}
          </button>
          <p className="text-sm text-gray-500 text-center mt-3">
            By submitting, you agree to our terms and conditions. Our admission team will contact you within 3 working days.
          </p>
        </div>
      </form>
    </div>
  );
};

export default AdmissionForm;
```

### 5.3 Sample API Endpoint for Fetching Student Results (Node.js/Express)

```javascript
// server/src/routes/students.js
const express = require('express');
const router = express.Router();
const { protect, authorize } = require('../middleware/auth');
const Result = require('../models/Result');
const Student = require('../models/Student');

// @route   GET /api/students/results/:studentId
// @desc    Get all published results for a student
// @access  Private (Student/Parent/Admin only)
router.get('/results/:studentId', protect, async (req, res) => {
  try {
    // Verify ownership or admin privileges
    const student = await Student.findById(req.params.studentId).populate('userId');
    
    if (!student) {
      return res.status(404).json({ message: 'Student not found' });
    }

    // Check if user is authorized to view this student's results
    const isOwner = student.userId._id.toString() === req.user._id.toString();
    const isAdmin = req.user.role === 'admin';
    const isParent = req.user.role === 'parent'; // Assuming parent can view their child's results

    if (!isOwner && !isAdmin && !isParent) {
      return res.status(403).json({ message: 'Not authorized to view these results' });
    }

    // Fetch only published results
    const results = await Result.find({ 
      student: req.params.studentId,
      published: true 
    })
    .populate('marks.subject', 'subjectName subjectCode')
    .sort('-publishedDate');

    if (results.length === 0) {
      return res.status(404).json({ message: 'No published results found' });
    }

    res.status(200).json({
      success: true,
      count: results.length,
      data: results
    });

  } catch (error) {
    console.error('Error fetching results:', error);
    res.status(500).json({ message: 'Server error while fetching results' });
  }
});

// @route   GET /api/students/result/:studentId/:examType
// @desc    Get specific exam result for a student
// @access  Private (Student/Parent/Admin only)
router.get('/result/:studentId/:examType', protect, async (req, res) => {
  try {
    const { studentId, examType } = req.params;

    const student = await Student.findById(studentId);
    if (!student) {
      return res.status(404).json({ message: 'Student not found' });
    }

    // Authorization check (same as above)
    const isOwner = student.userId.toString() === req.user._id.toString();
    const isAdmin = req.user.role === 'admin';
    
    if (!isOwner && !isAdmin) {
      return res.status(403).json({ message: 'Not authorized' });
    }

    const result = await Result.findOne({ 
      student: studentId,
      examType,
      published: true 
    }).populate('marks.subject', 'subjectName subjectCode');

    if (!result) {
      return res.status(404).json({ message: 'Result not found or not yet published' });
    }

    res.status(200).json({
      success: true,
      data: result
    });

  } catch (error) {
    console.error('Error fetching specific result:', error);
    res.status(500).json({ message: 'Server error' });
  }
});

module.exports = router;
```

```javascript
// server/src/middleware/auth.js (Supporting middleware)
const jwt = require('jsonwebtoken');
const User = require('../models/User');

exports.protect = async (req, res, next) => {
  let token;

  // Check for token in Authorization header
  if (req.headers.authorization && req.headers.authorization.startsWith('Bearer')) {
    token = req.headers.authorization.split(' ')[1];
  }

  if (!token) {
    return res.status(401).json({ message: 'Not authorized to access this route' });
  }

  try {
    const decoded = jwt.verify(token, process.env.JWT_SECRET);
    req.user = await User.findById(decoded.id).select('-password');
    
    if (!req.user) {
      return res.status(401).json({ message: 'User not found' });
    }

    next();
  } catch (error) {
    return res.status(401).json({ message: 'Not authorized, token failed' });
  }
};

exports.authorize = (...roles) => {
  return (req, res, next) => {
    if (!roles.includes(req.user.role)) {
      return res.status(403).json({ 
        message: `User role '${req.user.role}' is not authorized to access this route` 
      });
    }
    next();
  };
};
```

---

## 6. Security Considerations

When handling sensitive student data and financial transactions, implement these **5 critical security measures**:

### 1. **Data Encryption & Secure Transmission**
- **HTTPS Everywhere:** Force SSL/TLS encryption for all communications using Let's Encrypt or similar
- **Database Encryption:** Encrypt sensitive fields (passwords, personal information) at rest using AES-256
- **Password Hashing:** Use bcrypt with salt rounds (minimum 12) for all passwords
- **Environment Variables:** Never hardcode secrets; use `.env` files with proper access controls

### 2. **Role-Based Access Control (RBAC)**
- Implement strict middleware to verify user roles before granting access to resources
- Ensure students can only view their own data, teachers can only modify their assigned classes
- Admin actions should be logged and require additional verification for critical operations
- Use JWT tokens with short expiration times (15-30 minutes) and refresh tokens

### 3. **Input Validation & Sanitization**
- Validate ALL inputs on both client and server sides using libraries like Zod or Joi
- Sanitize user inputs to prevent SQL/NoSQL injection attacks
- Implement rate limiting (express-rate-limit) to prevent brute force attacks
- Use parameterized queries and avoid direct query concatenation

### 4. **Payment Security Compliance**
- **PCI-DSS Compliance:** Never store credit card information directly; use tokenization via Stripe/Razorpay
- **Secure Payment Gateway:** Redirect users to payment provider's secure page or use embedded elements with proper iframe security
- **Transaction Verification:** Implement webhook verification to confirm payment authenticity
- **Audit Logs:** Maintain detailed logs of all financial transactions with timestamps and IP addresses

### 5. **Regular Security Audits & Monitoring**
- **Dependency Scanning:** Use tools like npm audit, Snyk, or Dependabot to identify vulnerable packages
- **Security Headers:** Implement Helmet.js middleware for XSS protection, content security policy, and clickjacking prevention
- **Session Management:** Implement automatic logout after inactivity, limit concurrent sessions
- **Backup & Recovery:** Regular encrypted backups with tested recovery procedures
- **Incident Response Plan:** Documented procedures for data breaches, including notification protocols

---

## 7. Implementation Roadmap

### Phase 1: Foundation (Weeks 1-2)
- Set up project structure and development environment
- Configure database and authentication system
- Build public-facing pages (Home, About, Contact, Gallery)

### Phase 2: Core Features (Weeks 3-4)
- Implement admission form with document upload
- Create user registration and login flows
- Build basic dashboards for each role

### Phase 3: Advanced Functionality (Weeks 5-6)
- Develop attendance, homework, and results modules
- Integrate fee payment gateway
- Add admin management features

### Phase 4: Testing & Deployment (Weeks 7-8)
- Conduct security audits and penetration testing
- Perform user acceptance testing with stakeholders
- Deploy to production with monitoring setup

---

## 8. Conclusion

This specification provides a comprehensive foundation for building the SNPS school portal. The chosen MERN stack offers scalability, security, and maintainability while meeting all functional requirements. The modular architecture allows for incremental development and easy future enhancements.

**Next Steps:**
1. Review and approve this specification
2. Set up development environment and repositories
3. Begin Phase 1 implementation
4. Establish regular stakeholder feedback loops

For questions or clarifications, refer to the documentation in the `/docs` folder or contact the development team.
