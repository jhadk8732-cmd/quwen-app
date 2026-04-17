# SNPS School Portal

A comprehensive dynamic school management portal for students (Class 1-10), parents, teachers, and administrators.

## 🏫 Features

### Public Pages (No Login Required)
- **Home** - Hero section with school motto, latest news ticker, quick links
- **About Us** - History, Vision, Mission, Principal's Message
- **Faculty** - Teacher profiles with photos and qualifications
- **Gallery** - Photo album of school events
- **Fee Structure** - Detailed fee tables for Class 1-10
- **Contact Us** - Map integration, contact form, address details
- **Admission Form** - Online admission application with validation

### Private Portals (Login Required)
- **Student/Parent Dashboard**
  - View attendance records
  - Download homework/assignments
  - Check exam results
  - Online fee payment
  - Download admit cards

- **Teacher Dashboard**
  - Upload homework and assignments
  - Mark student attendance
  - Enter marks and results
  - View class schedules

- **Admin Dashboard**
  - Manage users (students/teachers)
  - Approve/reject admissions
  - Update news and events
  - Manage fee records
  - Generate reports

## 🛠️ Tech Stack

### Frontend
- React.js 18+ with Vite
- Tailwind CSS (mobile-first responsive design)
- React Router DOM
- Axios
- React Hook Form + Zod (validation)
- Recharts (data visualization)

### Backend
- Node.js with Express.js
- MongoDB with Mongoose
- JWT authentication
- Bcrypt.js (password hashing)
- Multer (file uploads)
- Nodemailer (email notifications)

### Security & Tools
- Cloudinary (media storage)
- Stripe/Razorpay (payment gateway)
- Helmet.js (security headers)
- Express Rate Limit (DDoS protection)

## 📁 Project Structure

```
snps-school-portal/
├── client/                 # React frontend
│   ├── src/
│   │   ├── components/    # Reusable UI components
│   │   ├── dashboard/     # Role-specific dashboards
│   │   ├── pages/         # Page components
│   │   ├── hooks/         # Custom React hooks
│   │   └── utils/         # Helper functions
│   └── package.json
│
├── server/                # Node.js backend
│   ├── src/
│   │   ├── controllers/   # Business logic
│   │   ├── models/        # Mongoose schemas
│   │   ├── routes/        # API endpoints
│   │   └── middleware/    # Auth & validation
│   └── package.json
│
└── docs/                  # Documentation
    └── REQUIREMENTS.md
```

## 🚀 Quick Start

### Prerequisites
- Node.js (v18 or higher)
- MongoDB (local or Atlas)
- npm or yarn

### Installation

1. **Clone the repository**
```bash
cd snps-school-portal
```

2. **Install Backend Dependencies**
```bash
cd server
npm install
```

3. **Install Frontend Dependencies**
```bash
cd ../client
npm install
```

4. **Environment Configuration**

Create `.env` files in both `server/` and `client/` directories:

**Server `.env`:**
```env
PORT=5000
MONGODB_URI=mongodb://localhost:27017/snps-school
JWT_SECRET=your-super-secret-jwt-key
JWT_EXPIRE=30d
NODE_ENV=development
```

**Client `.env`:**
```env
VITE_API_URL=http://localhost:5000/api
```

5. **Run Development Servers**

Terminal 1 (Backend):
```bash
cd server
npm run dev
```

Terminal 2 (Frontend):
```bash
cd client
npm run dev
```

The application will be available at:
- Frontend: http://localhost:5173
- Backend API: http://localhost:5000

## 📊 Database Schema

The application uses MongoDB with the following collections:
- Users (authentication)
- Students
- Teachers
- Classes
- Subjects
- Attendance
- Results
- Fees
- Admissions
- Homework
- News

See `docs/REQUIREMENTS.md` for detailed schema definitions.

## 🔐 Security Features

1. **Data Encryption** - HTTPS, bcrypt password hashing, encrypted sensitive data
2. **Role-Based Access Control** - Strict middleware for user authorization
3. **Input Validation** - Client and server-side validation with Zod
4. **Payment Security** - PCI-DSS compliant payment gateway integration
5. **Security Monitoring** - Regular audits, dependency scanning, security headers

## 📝 API Documentation

Key API Endpoints:

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - User login
- `POST /api/auth/logout` - User logout

### Admissions
- `POST /api/admissions` - Submit admission application
- `GET /api/admissions` - Get all applications (Admin)
- `PUT /api/admissions/:id` - Update admission status (Admin)

### Students
- `GET /api/students/results/:studentId` - Get student results
- `GET /api/students/attendance/:studentId` - Get attendance records
- `GET /api/students/homework/:classId` - Get homework assignments

### Teachers
- `POST /api/teachers/attendance` - Mark attendance
- `POST /api/teachers/homework` - Upload homework
- `POST /api/teachers/results` - Enter student results

### Admin
- `GET /api/admin/users` - Manage all users
- `GET /api/admin/fees` - View fee records
- `POST /api/admin/news` - Publish news/events

See `docs/REQUIREMENTS.md` for complete API specifications.

## 👥 User Roles

| Role | Permissions |
|------|-------------|
| **Admin** | Full access to all features, user management, system configuration |
| **Teacher** | Upload homework, mark attendance, enter results, view assigned classes |
| **Student** | View own results, attendance, homework, download admit cards |
| **Parent** | View child's progress, pay fees, communicate with teachers |

## 🎨 Design Guidelines

- **Color Palette:** Blue (#1E40AF) and White with Yellow (#EAB308) accents
- **Typography:** Clean, readable fonts suitable for all ages
- **Responsive:** Mobile-first approach, works on all devices
- **Accessibility:** WCAG 2.1 compliant

## 📅 Implementation Roadmap

- **Phase 1 (Weeks 1-2):** Foundation setup, authentication, public pages
- **Phase 2 (Weeks 3-4):** Admission system, basic dashboards
- **Phase 3 (Weeks 5-6):** Advanced features (attendance, results, fees)
- **Phase 4 (Weeks 7-8):** Testing, security audit, deployment

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is proprietary software. All rights reserved.

## 📞 Support

For questions or support, please contact the development team or refer to the documentation in `/docs`.

---

**SNPS School Portal** - Empowering Education Through Technology
