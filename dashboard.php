<?php
require_once 'config.php';
session_start();

if (!isset($_SESSION['user_id'])) {
    header("Location: login.php");
    exit();
}

$user_id = $_SESSION['user_id'];
$role = $_SESSION['role'];

// Get user information
$stmt = $pdo->prepare("SELECT * FROM users WHERE id = ?");
$stmt->execute([$user_id]);
$user = $stmt->fetch();

// Get role-specific data
if ($role === 'jobseeker') {
    // Get all available jobs
    $stmt = $pdo->prepare("SELECT jobs.*, users.username as recruiter_name FROM jobs 
                          JOIN users ON jobs.recruiter_id = users.id
                          ORDER BY created_at DESC");
    $stmt->execute();
    $jobs = $stmt->fetchAll();

    // Get user's applications
    $stmt = $pdo->prepare("SELECT applications.*, jobs.title as job_title 
                          FROM applications 
                          JOIN jobs ON applications.job_id = jobs.id 
                          WHERE applications.user_id = ?");
    $stmt->execute([$user_id]);
    $applications = $stmt->fetchAll();
} else {
    // Get recruiter's posted jobs
    $stmt = $pdo->prepare("SELECT * FROM jobs WHERE recruiter_id = ? ORDER BY created_at DESC");
    $stmt->execute([$user_id]);
    $posted_jobs = $stmt->fetchAll();

    // Get applications for recruiter's jobs
    $stmt = $pdo->prepare("SELECT applications.*, jobs.title as job_title, users.username as applicant_name 
                          FROM applications 
                          JOIN jobs ON applications.job_id = jobs.id 
                          JOIN users ON applications.user_id = users.id 
                          WHERE jobs.recruiter_id = ?");
    $stmt->execute([$user_id]);
    $received_applications = $stmt->fetchAll();
}
?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Dashboard - Job Portal</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body { padding-top: 70px; }
        .dashboard-card {
            margin-bottom: 20px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }
        .status-badge {
            font-size: 0.8em;
            padding: 5px 10px;
        }
    </style>
</head>
<body>
    <?php include 'navbar.php'; ?>

    <div class="container">
        <h2 class="mb-4">Welcome, <?php echo htmlspecialchars($user['username']); ?>!</h2>

        <?php if ($role === 'jobseeker'): ?>
            <!-- Job Seeker Dashboard -->
            <div class="row">
                <div class="col-md-8">
                    <div class="card dashboard-card">
                        <div class="card-header">
                            <h4>Available Jobs</h4>
                        </div>
                        <div class="card-body">
                            <?php foreach ($jobs as $job): ?>
                                <div class="job-listing mb-3 p-3 border rounded">
                                    <h5><?php echo htmlspecialchars($job['title']); ?></h5>
                                    <p class="text-muted">Posted by: <?php echo htmlspecialchars($job['recruiter_name']); ?></p>
                                    <p><?php echo nl2br(htmlspecialchars($job['description'])); ?></p>
                                    <div class="d-flex justify-content-between align-items-center">
                                        <span class="text-muted">Location: <?php echo htmlspecialchars($job['location']); ?></span>
                                        <a href="apply.php?job_id=<?php echo $job['id']; ?>" class="btn btn-primary">Apply Now</a>
                                    </div>
                                </div>
                            <?php endforeach; ?>
                        </div>
                    </div>
                </div>
                <div class="col-md-4">
                    <div class="card dashboard-card">
                        <div class="card-header">
                            <h4>My Applications</h4>
                        </div>
                        <div class="card-body">
                            <?php foreach ($applications as $application): ?>
                                <div class="application-item mb-3 p-2 border rounded">
                                    <h6><?php echo htmlspecialchars($application['job_title']); ?></h6>
                                    <span class="badge bg-<?php echo $application['status'] === 'pending' ? 'warning' : ($application['status'] === 'shortlisted' ? 'success' : 'danger'); ?> status-badge">
                                        <?php echo ucfirst($application['status']); ?>
                                    </span>
                                    <p class="text-muted small mb-0">Applied on: <?php echo date('M d, Y', strtotime($application['created_at'])); ?></p>
                                </div>
                            <?php endforeach; ?>
                        </div>
                    </div>
                </div>
            </div>
        <?php else: ?>
            <!-- Recruiter Dashboard -->
            <div class="row">
                <div class="col-md-12 mb-4">
                    <a href="post-job.php" class="btn btn-primary">Post New Job</a>
                </div>
                <div class="col-md-6">
                    <div class="card dashboard-card">
                        <div class="card-header">
                            <h4>Posted Jobs</h4>
                        </div>
                        <div class="card-body">
                            <?php foreach ($posted_jobs as $job): ?>
                                <div class="job-item mb-3 p-3 border rounded">
                                    <h5><?php echo htmlspecialchars($job['title']); ?></h5>
                                    <p><?php echo nl2br(htmlspecialchars($job['description'])); ?></p>
                                    <div class="d-flex justify-content-between align-items-center">
                                        <span class="text-muted">Posted on: <?php echo date('M d, Y', strtotime($job['created_at'])); ?></span>
                                        <a href="edit-job.php?id=<?php echo $job['id']; ?>" class="btn btn-sm btn-outline-primary">Edit</a>
                                    </div>
                                </div>
                            <?php endforeach; ?>
                        </div>
                    </div>
                </div>
                <div class="col-md-6">
                    <div class="card dashboard-card">
                        <div class="card-header">
                            <h4>Received Applications</h4>
                        </div>
                        <div class="card-body">
                            <?php foreach ($received_applications as $application): ?>
                                <div class="application-item mb-3 p-3 border rounded">
                                    <h6><?php echo htmlspecialchars($application['job_title']); ?></h6>
                                    <p>Applicant: <?php echo htmlspecialchars($application['applicant_name']); ?></p>
                                    <div class="d-flex justify-content-between align-items-center">
                                        <span class="badge bg-<?php echo $application['status'] === 'pending' ? 'warning' : ($application['status'] === 'shortlisted' ? 'success' : 'danger'); ?> status-badge">
                                            <?php echo ucfirst($application['status']); ?>
                                        </span>
                                        <div class="btn-group">
                                            <a href="view-application.php?id=<?php echo $application['id']; ?>" class="btn btn-sm btn-outline-primary me-2">View Details</a>
                                            <!-- <a href="mailto:<?php echo $application['email']; ?>" class="btn btn-sm btn-outline-success">Contact</a> -->
                                        </div>
                                    </div>
                                </div>
                            <?php endforeach; ?>
                        </div>
                    </div>
                </div>
            </div>
        <?php endif; ?>
    </div>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>