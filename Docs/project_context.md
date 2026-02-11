# Horus Performance Monitoring Platform

## Tổng quan dự án

**Horus Performance Monitoring** là một nền tảng giám sát hiệu suất nhân viên toàn diện, bao gồm **Agent** cài đặt trên máy tính nhân viên để thu thập dữ liệu hoạt động và **Server** để xử lý, phân tích và trực quan hóa dữ liệu. Hệ thống hỗ trợ giám sát thời gian thực, phân tích năng suất bằng AI, và quản lý thiết bị từ xa.

---

## Kiến trúc tổng quan

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        HORUS PERFORMANCE MONITORING                    │
├─────────────────┬───────────────────────────────────────────────────────┤
│                 │                    SERVER (Backend)                   │
│   AGENT         │  ┌─────────┐  ┌──────────┐  ┌───────────────────┐   │
│   (Windows)     │  │   Api   │  │ AgentApi  │  │ AIImageAnalysis   │   │
│                 │  │ :4143   │  │  :4142    │  │  (Worker Service) │   │
│  .NET 8         │  └────┬────┘  └─────┬─────┘  └────────┬──────────┘  │
│  WinForms       │       │             │                  │             │
│                 │  ┌────┴─────────────┴──────────────────┴──────────┐  │
│  ┌───────────┐  │  │                    Core                        │  │
│  │ KeyLogger │  │  │          (Entities, DTOs, Interfaces)          │  │
│  │ Screen    │  │  └────────────────────┬───────────────────────────┘  │
│  │ Capture   │──│──── HTTP/SignalR ─────┤                              │
│  │ Browsing  │  │  ┌────────────────────┴───────────────────────────┐  │
│  │ History   │  │  │              Infrastructure                    │  │
│  │ DeviceLock│  │  │    (EF Core, Services, Persistence, MinIO)    │  │
│  │ AppLock   │  │  └────────────────────┬───────────────────────────┘  │
│  └───────────┘  │                       │                              │
│                 │  ┌────────┬───────────┼────────┬──────────┐         │
│                 │  │Postgres│   MinIO   │ Redis  │ RabbitMQ │         │
│                 │  │        │           │        │          │         │
│                 │  └────────┘  ┌────────┴──┐     └──────────┘         │
│                 │              │ClickHouse │                          │
│                 │              └───────────┘                          │
├─────────────────┴───────────────────────────────────────────────────────┤
│                       Docker Compose (pm-network)                      │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 1. Agent (Windows Desktop Client)

### Công nghệ
- **.NET 8** với **Windows Forms**
- SQLite cho local storage
- SignalR Client cho real-time communication
- Polly cho resilience patterns (retry, circuit breaker)
- Serilog cho structured logging
- AES-256-GCM encryption với Windows DPAPI

### Các module chính

| Module | Mô tả | Thư mục |
|--------|--------|---------|
| **KeyLogger** | Ghi nhận hoạt động bàn phím, nhóm text, lọc noise, phát hiện tổ hợp phím | `Features/KeyLogging/` |
| **Screen Capture** | Chụp ảnh màn hình thông minh theo activity detection, có privacy filter | `Features/ScreenCapture/` |
| **Browsing History** | Theo dõi lịch sử duyệt web từ Chrome/Edge (tất cả profiles) | `Features/BrowsingHistory/` |
| **Device Lock** | Khóa thiết bị từ xa, hiển thị màn hình khóa multi-monitor | `Features/DeviceLock/` |
| **Application Lock** | Chặn ứng dụng theo danh sách cấm, hiển thị warning popup | `Features/ApplicationLock/` |

### Kiến trúc Agent

| Component | Chức năng |
|-----------|-----------|
| `Program.cs` | Entry point, kiểm tra quyền Admin, khởi tạo headless mode |
| `MainForm.cs` | Container ứng dụng headless, tích hợp cross-system events |
| `AgentOrchestrator` | Quản lý lifecycle các module (start/stop) |
| `AgentSessionManager` | Quản lý session ID tập trung |
| `DataSyncService` | Đồng bộ dữ liệu lên server (Gzip compression) |
| `HeartbeatService` | Gửi heartbeat định kỳ lên server |
| `ConfigurationSyncService` | Đồng bộ cấu hình từ server (hot-reload) |
| `SignalRConnectionService` | Kết nối real-time hai chiều với server |
| `ApiClient` | HTTP client với Polly resilience policies |
| `StorageCleanupService` | Tự động dọn dẹp dữ liệu đã sync |

### Cơ chế hoạt động
1. Agent yêu cầu **quyền Administrator** để cài keyboard hooks và UI Automation
2. Chạy hoàn toàn **headless** (không UI, không system tray)
3. Giao tiếp giữa các module qua **EventBus** (event-driven)
4. Dữ liệu lưu local trên **SQLite** trước khi sync lên server
5. Hỗ trợ **auto-update** khi server có version mới

### Cấu hình
- File cấu hình chính: `Config/master-config.json`
- Các section: `KeyLogger`, `ScreenCapture`, `Sync`, `SignalR`, `ApplicationLock`

---

## 2. Server (Backend)

### Kiến trúc Clean Architecture

```
Api / AgentApi  →  Core  →  Infrastructure
(Controllers)     (Entities, DTOs, Interfaces)     (Services, Persistence, EF Core)
```

### 2.1. Api Project (Management API) — Port `4143`

API chính phục vụ **frontend quản lý** (dashboard). Bao gồm **51 controllers** xử lý:

| Nhóm | Controllers | Chức năng |
|------|-------------|-----------|
| **Auth & User** | `AuthController`, `UsersController`, `RolesController`, `PermissionsController`, `OrganizationsController` | Đăng ký, đăng nhập (JWT + Google), RBAC, quản lý tổ chức |
| **Agent Management** | `AgentController/`, `InstallController`, `KeepliveController`, `ConfigSettingsController` | Quản lý agent, cài đặt từ xa, keepalive, cấu hình remote |
| **Analytics & Productivity** | `ProductivityController`, `AnalyticsController/`, `AnalyticAgentController`, `ComparisonController` | Phân tích năng suất, thống kê activity, so sánh performance |
| **Monitoring Data** | `SnapshotDataController`, `BrowsingHistoriesController`, `ScreenCaptureVideosController` | Dữ liệu snapshot, lịch sử duyệt web, video screen capture |
| **Device & App Lock** | `DeviceLockController`, `ApplicationLockController` | Khóa thiết bị, chặn ứng dụng từ xa |
| **AI & Classification** | `AIEndpointController`, `GeminiController` | Quản lý AI endpoint, tích hợp Gemini |
| **Team & Goals** | `TeamsController`, `GoalsController`, `JobDescriptionsController` | Quản lý team, mục tiêu, mô tả công việc |
| **Reporting** | `ReportController`, `ServerLogsController`, `DataController` | Báo cáo, server logs, export dữ liệu |
| **Integration** | `JiraController`, `TrelloController` | Tích hợp Jira, Trello |
| **Real-time** | `CommandSignalRController`, `AgentsSignalRController` | Gửi command real-time đến agent qua SignalR |
| **Tags & Categories** | `TagsController`, `UsageTagsController`, `CategoriesController` | Phân loại ứng dụng/website, tagging |

### 2.2. AgentApi Project (Agent-facing API) — Port `4142`

API riêng phục vụ **Agent** kết nối. Bao gồm **8 controllers**:

| Controller | Chức năng |
|------------|-----------|
| `SyncController` | Nhận dữ liệu sync từ agent (snapshot, screen capture, key events) |
| `BrowsingHistoriesController` | Nhận batch sync lịch sử duyệt web |
| `AgentLogsController` | Nhận logs từ agent |
| `ManageController` | Quản lý agent (register, config, version check) |
| `InstallController` | Cài đặt agent mới |
| `LocationTrackingController` | Theo dõi vị trí |
| `MessagesController` | Hệ thống tin nhắn |
| `TelemetryController` | Thu thập telemetry data |

### 2.3. Core Project

Chứa **65 entities**, DTOs, và interfaces. Các entity chính:

| Entity | Mô tả |
|--------|--------|
| `Agent` | Thông tin agent (tên máy, OS, IP, version, trạng thái) |
| `Organization` | Tổ chức (multi-tenant) |
| `User` | Người dùng quản lý |
| `Team` / `TeamAgent` | Nhóm và phân công agent |
| `SnapshotData` | Dữ liệu snapshot (process, window title, URL) |
| `BrowsingHistory` | Lịch sử duyệt web |
| `ScreenCapture` / `ScreenCaptureVideo` | Ảnh/video chụp màn hình |
| `KeyEvent` | Sự kiện bàn phím |
| `Session` / `Event` / `AppEvent` | Session và activity events |
| `DeviceLock` / `ApplicationLock` | Quy tắc khóa thiết bị/ứng dụng |
| `ProductivityAnalysis` | Kết quả phân tích năng suất AI |
| `Goal` / `GoalValue` | Mục tiêu và giá trị đo lường |
| `ConfigSetting` | Cấu hình remote |
| `License` / `SubscriptionStatus` | Quản lý license |
| `UsageTag` / `Tag` | Phân loại usage |
| `Warning` / `CoachingOpportunity` | Cảnh báo và gợi ý coaching |

### 2.4. Infrastructure Project

Chứa **40+ services** xử lý business logic:

| Service | Chức năng |
|---------|-----------|
| `ProductivityService` (339KB) | Phân tích năng suất (service lớn nhất) |
| `SnapshotDataService` | Xử lý và tổng hợp snapshot data |
| `WebUsageClassificationService` | Phân loại website (productive/unproductive) |
| `TechnologyUtilizationService` | Phân tích mức độ sử dụng công nghệ |
| `CoachingOpportunityService` | Phát hiện cơ hội coaching |
| `OrganizationHealthService` | Đánh giá sức khỏe tổ chức |
| `WorkforceUtilizationService` | Phân tích hiệu suất nhân lực |
| `GoalService` | Quản lý và tracking mục tiêu |
| `LicenseService` | Quản lý license RSA |
| `MinIOService` | Lưu trữ file (screenshots, videos) trên MinIO |
| `ClickHouseService` | Dual-write sang ClickHouse cho analytics |
| `EmailService` | Gửi email (MailKit) |
| `JwtService` | Xác thực JWT |
| `ConfigSettingService` | Quản lý cấu hình remote |
| `FocusAnalyticsService` | Phân tích focus time |

**Persistence**: Entity Framework Core 8.0 với PostgreSQL, **100 migrations**, Fluent API configuration cho 62 entities.

### 2.5. AIImageAnalysis Project (Worker Service)

Service phân tích ảnh/video bằng AI:

| Worker | Chức năng |
|--------|-----------|
| `ImagePrefetchWorker` | Tải trước ảnh từ MinIO |
| `PrefetchedImageAnalysisWorker` | Phân tích ảnh đã tải bằng AI |
| `ProductivityAnalysisAIWorker` | Phân tích năng suất qua AI |
| `ProductivityAnalysisWorker` | Xử lý kết quả phân tích năng suất |
| `VideoGenerationService` | Tạo video từ screenshots |
| `VideoPrefetchWorker` | Tải trước video |
| `AnalysisImageByAI` | Logic phân tích ảnh bằng AI (Gemini) |

### 2.6. WorkerService Project

Background worker xử lý message queue (RabbitMQ consumers).

### 2.7. SignalR Hubs

| Hub | Chức năng |
|-----|-----------|
| `AgentsHub` | Kết nối real-time với agents |
| `KeepliveHub` | Theo dõi trạng thái online/offline |
| `BaseHub` | Base hub với connection management |

---

## 3. Hạ tầng (Infrastructure)

### Docker Services

| Service | Image | Port | Mục đích |
|---------|-------|------|----------|
| **PostgreSQL 15** | `postgres:15-alpine` | Configurable | Database chính |
| **MinIO** | `minio/minio:latest` | 9000/9001 | Object storage (screenshots, videos, files) |
| **RabbitMQ 3** | `rabbitmq:3-management-alpine` | 5672/15672 | Message queue |
| **Redis 7** | `redis:7-alpine` | 6379 | Caching |
| **ClickHouse** | `clickhouse/clickhouse-server:latest` | 8123/9000 | Analytics (OLAP) |

### Docker Compose Files

| File | Nội dung |
|------|----------|
| `docker-compose-infra.yml` | PostgreSQL, MinIO, RabbitMQ, Redis |
| `docker-compose-app.yml` | Api service (port 4143) |
| `docker-compose-agent.yml` | AgentApi (port 4142) + WorkerService |
| `docker-compose-clickhouse.yml` | ClickHouse server |
| `docker-compose-ai-image-analysis.yml` | AI Image Analysis worker |

Tất cả services nằm trên cùng network: **`pm-network`**

---

## 4. Luồng dữ liệu chính

```
Agent (Windows)
    │
    ├── Thu thập keylog, screen capture, browsing history, snapshot
    ├── Lưu local (SQLite) → Gzip compress → HTTP sync
    │
    ▼
AgentApi (:4142)
    │
    ├── /api/sync          → Nhận snapshot, screen capture, key events
    ├── /api/browsing      → Nhận lịch sử duyệt web (batch)
    ├── /api/agent-logs    → Nhận agent logs
    │
    ▼
Infrastructure (EF Core → PostgreSQL)
    │
    ├── Dual-write → ClickHouse (analytics)
    ├── Files      → MinIO (screenshots, videos)
    ├── Messages   → RabbitMQ → WorkerService
    │
    ▼
AIImageAnalysis Worker
    │
    ├── Prefetch images từ MinIO
    ├── Phân tích bằng Gemini AI
    ├── Lưu kết quả ProductivityAnalysis
    │
    ▼
Api (:4143) → Frontend Dashboard
    │
    ├── Analytics, productivity reports
    ├── Real-time agent status (SignalR)
    ├── Remote device/app lock commands
    └── Team management, goals, coaching
```

---

## 5. Bảo mật

| Tính năng | Chi tiết |
|-----------|----------|
| **Authentication** | JWT + Google OAuth2 + API Key |
| **Authorization** | RBAC (Role-Based Access Control) với dynamic permissions |
| **Agent Security** | AES-256-GCM encryption, Windows DPAPI key protection |
| **API Key** | Hash trước khi lưu, không bao giờ lưu plaintext |
| **License** | RSA public/private key validation |
| **Privacy Filter** | Lọc nội dung nhạy cảm trước khi chụp màn hình |

---

## 6. Build & Deployment

### Build Server
```bash
# Build toàn bộ solution
dotnet build Server.sln

# Chạy Api project
dotnet run --project Api/Api.csproj

# EF Migrations
dotnet-ef database update
dotnet-ef migrations add <MigrationName>
```

### Build Agent
```powershell
# Publish self-contained Windows executable
dotnet publish -c Release -r win-x64 --self-contained
```

### Deploy bằng Docker
```bash
# Quản lý toàn bộ services
./docker-manager.sh              # Start all
./docker-manager.sh up_app       # Start API only
```

---

## 7. Cấu trúc thư mục

```
BackendAndAgent/
├── Agent/                          # Windows Desktop Agent
│   ├── Features/
│   │   ├── Agent/                  # Core services (sync, heartbeat, orchestrator)
│   │   ├── KeyLogging/             # Keyboard monitoring
│   │   ├── ScreenCapture/          # Screenshot capture
│   │   ├── BrowsingHistory/        # Browser history tracking
│   │   ├── DeviceLock/             # Remote device locking
│   │   └── ApplicationLock/        # Application blocking
│   ├── Shared/                     # Shared utilities, encryption, config
│   ├── Config/                     # master-config.json
│   ├── Program.cs                  # Entry point
│   └── MainForm.cs                 # Headless app container
│
├── Server/
│   ├── Api/                        # Management API (:4143)
│   │   ├── Controllers/            # 51 controllers
│   │   ├── Hubs/                   # SignalR hubs
│   │   ├── Services/               # API-level services
│   │   ├── Authorization/          # Auth policies
│   │   ├── Middlewares/            # Error handling, logging
│   │   └── Jobs/                   # Background jobs
│   │
│   ├── AgentApi/                   # Agent-facing API (:4142)
│   │   ├── Controllers/            # 8 controllers
│   │   └── Services/               # Agent-specific services
│   │
│   ├── Core/                       # Domain layer
│   │   ├── Entities/               # 65 entity classes
│   │   ├── Dtos/                   # Data Transfer Objects
│   │   ├── Interfaces/             # Service interfaces
│   │   └── Share/                  # Shared constants, enums
│   │
│   ├── Infrastructure/             # Data access layer
│   │   ├── Services/               # 40+ business services
│   │   ├── Persistence/            # EF Core DbContext (62 configs)
│   │   ├── Migrations/             # 100 EF migrations
│   │   └── Interfaces/             # Repository interfaces
│   │
│   ├── AIImageAnalysis/            # AI analysis workers
│   ├── WorkerService/              # RabbitMQ consumers
│   ├── Docs/                       # API documentation
│   └── docker-compose-*.yml        # Docker configurations
│
└── BackendAndAgent.sln             # Root solution file
```

---

## 8. Tech Stack tổng hợp

| Layer | Technology |
|-------|------------|
| **Agent Runtime** | .NET 8, Windows Forms, SQLite, SignalR Client |
| **Backend Framework** | ASP.NET Core 8, Entity Framework Core 8 |
| **Database (OLTP)** | PostgreSQL 15 |
| **Database (OLAP)** | ClickHouse |
| **Object Storage** | MinIO |
| **Message Queue** | RabbitMQ |
| **Cache** | Redis |
| **AI/ML** | Google Gemini API |
| **Real-time** | SignalR (WebSocket) |
| **Authentication** | JWT, Google OAuth2, API Key |
| **Resilience** | Polly (Retry, Circuit Breaker) |
| **Logging** | Serilog (structured logging) |
| **Encryption** | AES-256-GCM, RSA, Windows DPAPI |
| **Containerization** | Docker, Docker Compose |
| **Integrations** | Jira, Trello, MailKit |