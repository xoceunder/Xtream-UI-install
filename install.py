#!/usr/bin/python3
# -*- coding: utf-8 -*-
import getpass, pwd, signal, re, tarfile, posixpath, tempfile, subprocess, os, random, string, sys, shutil, socket, zipfile, json, base64, io, time
from itertools import cycle
from zipfile import ZipFile
from urllib.request import urlopen
REPO_RAW = "https://bitbucket.org/xc-ui/xtream-ui-install/raw/main/"
PANEL = "/home/xtreamcodes/iptv_xtream_codes"
PANEL_HOME = "/home/xtreamcodes"
XC_DB = "xtream_iptvpro"
XC_SERVICE = "xtreamcodes.service"
XC_MOUNTS = (PANEL + "/streams", PANEL + "/tmp")
LEGACY_SUDO = "xtreamcodes ALL = (root) NOPASSWD: /sbin/iptables, /usr/bin/chattr, /usr/bin/python3, /usr/bin/python"
VERSION = "1.1.0"
rDownloadURL = {"main": "https://bitbucket.org/xc-ui/xtream-ui-install/raw/main/main_xui_xoceunder.tar.gz", "sub": "https://bitbucket.org/xc-ui/xtream-ui-install/raw/main/sub_xui_xoceunder.tar.gz"}
rPackages = ["cpufrequtils", "iproute2", "net-tools", "dirmngr", "gpg-agent", "software-properties-common", "libcurl4", "libxslt1-dev", "libgeoip-dev", "libonig-dev", "e2fsprogs", "wget", "sysstat", "alsa-utils", "v4l-utils", "mcrypt", "nscd", "htop", "iptables-persistent", "libjpeg-dev", "libpng-dev", "php-ssh2", "xz-utils", "curl", "zip", "unzip", "mc", "libpng16-16", "rsync", "libmaxminddb0", "libmaxminddb-dev", "python3-paramiko", "python-is-python3", "mariadb-server"]
rRemove = ["mysql-server"]
rInstall = {"MAIN": "main", "LB": "sub"}
rUpdate = {"UPDATE": "update"}
rMySQLCnf = base64.b64decode("IyBYdHJlYW0gQ29kZXMKCltjbGllbnRdCnBvcnQgICAgICAgICAgICA9IDMzMDYKCltteXNxbGRfc2FmZV0KbmljZSAgICAgICAgICAgID0gMAoKW215c3FsZF0KdXNlciAgICAgICAgICAgID0gbXlzcWwKcG9ydCAgICAgICAgICAgID0gNzk5OQpiYXNlZGlyICAgICAgICAgPSAvdXNyCmRhdGFkaXIgICAgICAgICA9IC92YXIvbGliL215c3FsCnRtcGRpciAgICAgICAgICA9IC90bXAKbGMtbWVzc2FnZXMtZGlyID0gL3Vzci9zaGFyZS9teXNxbApza2lwLWV4dGVybmFsLWxvY2tpbmcKc2tpcC1uYW1lLXJlc29sdmU9MQoKYmluZC1hZGRyZXNzICAgICAgICAgICAgPSAqCmtleV9idWZmZXJfc2l6ZSA9IDEyOE0KCm15aXNhbV9zb3J0X2J1ZmZlcl9zaXplID0gNE0KbWF4X2FsbG93ZWRfcGFja2V0ICAgICAgPSA2NE0KbXlpc2FtLXJlY292ZXItb3B0aW9ucyA9IEJBQ0tVUAptYXhfbGVuZ3RoX2Zvcl9zb3J0X2RhdGEgPSA4MTkyCnF1ZXJ5X2NhY2hlX2xpbWl0ICAgICAgID0gNE0KcXVlcnlfY2FjaGVfc2l6ZSAgICAgICAgPSAwCnF1ZXJ5X2NhY2hlX3R5cGUJPSAwCgpleHBpcmVfbG9nc19kYXlzICAgICAgICA9IDEwCm1heF9iaW5sb2dfc2l6ZSAgICAgICAgID0gMTAwTQoKbWF4X2Nvbm5lY3Rpb25zICA9IDIwMDAgI3JlY29tbWVuZGVkIGZvciAxNkdCIHJhbSAKYmFja19sb2cgPSA0MDk2Cm9wZW5fZmlsZXNfbGltaXQgPSAxNjM4NAppbm5vZGJfb3Blbl9maWxlcyA9IDE2Mzg0Cm1heF9jb25uZWN0X2Vycm9ycyA9IDMwNzIKdGFibGVfb3Blbl9jYWNoZSA9IDQwOTYKdGFibGVfZGVmaW5pdGlvbl9jYWNoZSA9IDQwOTYKCgp0bXBfdGFibGVfc2l6ZSA9IDFHCm1heF9oZWFwX3RhYmxlX3NpemUgPSAxRwoKaW5ub2RiX2J1ZmZlcl9wb29sX3NpemUgPSAxMkcgI3JlY29tbWVuZGVkIGZvciAxNkdCIHJhbQppbm5vZGJfYnVmZmVyX3Bvb2xfaW5zdGFuY2VzID0gMQppbm5vZGJfcmVhZF9pb190aHJlYWRzID0gNjQKaW5ub2RiX3dyaXRlX2lvX3RocmVhZHMgPSA2NAppbm5vZGJfdGhyZWFkX2NvbmN1cnJlbmN5ID0gMAppbm5vZGJfZmx1c2hfbG9nX2F0X3RyeF9jb21taXQgPSAwCmlubm9kYl9mbHVzaF9tZXRob2QgPSBPX0RJUkVDVApwZXJmb3JtYW5jZV9zY2hlbWEgPSBPTgppbm5vZGItZmlsZS1wZXItdGFibGUgPSAxCmlubm9kYl9pb19jYXBhY2l0eT0yMDAwMAppbm5vZGJfdGFibGVfbG9ja3MgPSAwCmlubm9kYl9sb2NrX3dhaXRfdGltZW91dCA9IDAKaW5ub2RiX2RlYWRsb2NrX2RldGVjdCA9IDAKaW5ub2RiX2xvZ19maWxlX3NpemUgPSA1MTJNCgpzcWwtbW9kZT0iTk9fRU5HSU5FX1NVQlNUSVRVVElPTiIKCltteXNxbGR1bXBdCnF1aWNrCnF1b3RlLW5hbWVzCm1heF9hbGxvd2VkX3BhY2tldCAgICAgID0gMTZNCgpbbXlzcWxdCgpbaXNhbWNoa10Ka2V5X2J1ZmZlcl9zaXplICAgICAgICAgICAgICA9IDE2TQo=")
rSysCtl = "# XtreamCodes\n\nnet.ipv4.tcp_congestion_control = bbr\nnet.core.default_qdisc = fq\nnet.ipv4.tcp_rmem = 8192 87380 134217728\nnet.ipv4.udp_rmem_min = 16384\nnet.core.rmem_default = 262144\nnet.core.rmem_max = 268435456\nnet.ipv4.tcp_wmem = 8192 65536 134217728\nnet.ipv4.udp_wmem_min = 16384\nnet.core.wmem_default = 262144\nnet.core.wmem_max = 268435456\nnet.core.somaxconn = 1000000\nnet.core.netdev_max_backlog = 250000\nnet.core.optmem_max = 65535\nnet.ipv4.tcp_max_tw_buckets = 1440000\nnet.ipv4.tcp_max_orphans = 16384\nnet.ipv4.ip_local_port_range = 2000 65000\nnet.ipv4.tcp_no_metrics_save = 1\nnet.ipv4.tcp_slow_start_after_idle = 0\nnet.ipv4.tcp_fin_timeout = 15\nnet.ipv4.tcp_keepalive_time = 300\nnet.ipv4.tcp_keepalive_probes = 5\nnet.ipv4.tcp_keepalive_intvl = 15\nfs.file-max=20970800\nfs.nr_open=20970800\nfs.aio-max-nr=20970800\nnet.ipv4.tcp_timestamps = 1\nnet.ipv4.tcp_window_scaling = 1\nnet.ipv4.tcp_mtu_probing = 1\nnet.ipv4.route.flush = 1\nnet.ipv6.route.flush = 1"

initd_script = """#!/bin/sh
### BEGIN INIT INFO
# Provides:          xtreamcodes
# Required-Start:    $network $local_fs $remote_fs $time
# Required-Stop:     $network $local_fs $remote_fs
# Default-Start:     2 3 4 5
# Default-Stop:      0 1 6
# Short-Description: Xtream Codes IPTV Panel
# Description:       Controla el servicio Xtream Codes IPTV Panel (start|stop|restart|reload)
### END INIT INFO
SCRIPT=/home/xtreamcodes/iptv_xtream_codes/xtreamcodes
NAME=xtreamcodes

case "$1" in
  start)
    $SCRIPT start
    ;;
  stop)
    $SCRIPT stop
    ;;
  restart)
    $SCRIPT restart
    ;;
  reload)
    $SCRIPT reload
    ;;
  status)
    pids=$(pgrep -u xtreamcodes nginx | wc -l)
    if [ "$pids" -gt 0 ]; then
      echo "$NAME is running"
    else
      echo "$NAME is stopped"
    fi
    ;;
  *)
    echo "Usage: /etc/init.d/$NAME {start|stop|restart|reload|status}"
    exit 1
    ;;
esac

exit 0

"""

if sys.version_info.major != 3:
    printc("Please run with python3.")
    sys.exit(1)

rPath = os.path.dirname(os.path.realpath(__file__))

rVersions = {
    "18.04": "bionic",
    "20.04": "focal",
    "22.04": "jammy",
    "24.04": "noble"
}

class col:
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m' # orange on some systems
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    LIGHT_GRAY = '\033[37m'
    DARK_GRAY = '\033[90m'
    BRIGHT_RED = '\033[91m'
    BRIGHT_GREEN = '\033[92m'
    BRIGHT_YELLOW = '\033[93m'
    BRIGHT_BLUE = '\033[94m'
    BRIGHT_MAGENTA = '\033[95m'
    BRIGHT_CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    ENDC = '\033[0m'

def generate(length=19): return ''.join(random.choice(string.ascii_letters + string.digits) for i in range(length))

def getIP():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    return s.getsockname()[0]

def getVersion():
    try: return subprocess.check_output("lsb_release -d".split()).decode().strip().split(":")[-1].strip()
    except: return ""
  
def getCodename():
    try: return os.popen("lsb_release -sc").read().strip()
    except: return ""

def printc(rText, rColour=col.BRIGHT_GREEN, rPadding=0, rLimit=46):
    print("%s ┌─────────────────────────────────────────────────┐ %s" % (rColour, col.ENDC))
    for i in range(rPadding): print("%s │                                                 │ %s" % (rColour, col.ENDC))
    array = [rText[i:i+rLimit] for i in range(0, len(rText), rLimit)]
    for i in array : print("%s │ %s%s%s │ %s" % (rColour, " "*round(23-(len(i)/2)), i, " "*round(46-(22-(len(i)/2))-len(i)), col.ENDC))
    for i in range(rPadding): print("%s │                                                 │ %s" % (rColour, col.ENDC))
    print("%s └─────────────────────────────────────────────────┘ %s" % (rColour, col.ENDC))
    print(" ")
    
def is_installed(package_name):
    try:
        subprocess.run(['dpkg', '-s', package_name], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return True
    except subprocess.CalledProcessError:
        return False

def prepare(rType="MAIN", reinstall=False):
    global rPackages, rRemove, rVersions
    packages = list(dict.fromkeys(p for p in rPackages if rType == "MAIN" or p != "mariadb-server"))
    printc("Preparing Installation")
    if os.path.isfile('/home/xtreamcodes/iptv_xtream_codes/config'):
        shutil.copyfile('/home/xtreamcodes/iptv_xtream_codes/config', '/tmp/config.xtmp')
    printc("Updating Operating System")
    os.system("apt-get update > /dev/null 2>&1")
    if not reinstall:
        os.system("apt-get -y full-upgrade > /dev/null 2>&1")
    if rType == "MAIN" and not is_installed("mariadb-server"):
        os.system("sudo apt-get -yq install software-properties-common > /dev/null 2>&1")
        os.system("curl -LsS https://r.mariadb.com/downloads/mariadb_repo_setup | sudo bash -s -- --mariadb-server-version='mariadb-11.5' > /dev/null 2>&1")
        printc("Adding repo: Ubuntu %s" % getCodename())
        os.system("apt-get update > /dev/null 2>&1")
    for rPackage in ([] if reinstall else rRemove):
        if is_installed(rPackage):
            printc("Removing %s" % rPackage)
            os.system("sudo DEBIAN_FRONTEND=noninteractive apt-get remove %s >/dev/null 2>&1" % rPackage)
    for rPackage in packages:
        if not is_installed(rPackage):
            printc("Installing %s" % rPackage)
            subprocess.run(f"sudo DEBIAN_FRONTEND=noninteractive apt-get install {rPackage} -yq > /dev/null 2>&1", shell=True)
    if not is_installed("libssl1.1"):
        printc("Installing libssl1.1")
        cmd = '''
        curl -L -f -s -A "Mozilla/5.0" \
        -o /tmp/libssl1.1.deb \
        "http://archive.ubuntu.com/ubuntu/pool/main/o/openssl/libssl1.1_1.1.0g-2ubuntu4_amd64.deb" \
        && sudo dpkg -i /tmp/libssl1.1.deb > /dev/null 2>&1 \
        && rm -f /tmp/libssl1.1.deb
        '''
        subprocess.run(cmd, shell=True, check=True)
    os.system("apt-get install -f -y >/dev/null 2>&1") # Clean up above
    if rType == "MAIN":
        os.system("systemctl start mariadb >/dev/null 2>&1")
    try:
        subprocess.check_output(["getent", "passwd", "xtreamcodes"], stderr=subprocess.DEVNULL)
    except:
        # Create User
        printc("Creating user xtreamcodes")
        os.system("adduser --system --shell /bin/false --group --disabled-login xtreamcodes >/dev/null 2>&1")
    if not os.path.exists("/home/xtreamcodes"): os.mkdir("/home/xtreamcodes")
    return True

def run_quiet(args, **kwargs):
    """Run a command without showing command output/progress."""
    return subprocess.run(args, stdout=subprocess.DEVNULL,
                          stderr=subprocess.DEVNULL, check=True, **kwargs)


def download_file(url, destination):
    # -s disables the transfer meter; -S keeps curl errors in captured stderr.
    result = subprocess.run(["curl", "-fsSL", "--retry", "3",
                             "--connect-timeout", "30", "-A", "Mozilla/5.0",
                             "-o", destination, url],
                            stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    if result.returncode or not os.path.isfile(destination) or os.path.getsize(destination) == 0:
        if os.path.exists(destination):
            os.unlink(destination)
        raise RuntimeError("Download failed: " + url)


def validate_service(path):
    if not os.path.isfile(path) or os.path.islink(path):
        return False
    with open(path, "rb") as handle:
        header = handle.read(256)
    # The legacy service is an executable script or binary, not an HTML error page.
    return header.startswith(b"#!") or header.startswith(b"\x7fELF")


def stage_software(rType, tmp):
    """Download and unpack before touching an existing installation."""
    printc("Downloading Software")
    archive = os.path.join(tmp, "xtreamcodes.tar.gz")
    download_file(rDownloadURL[rInstall[rType]], archive)
    staging = os.path.join(tmp, "staged")
    os.mkdir(staging)
    with tarfile.open(archive, "r:gz") as bundle:
        for member in bundle.getmembers():
            name = posixpath.normpath(member.name)
            if name == "." and member.isdir():
                continue
            if name != "iptv_xtream_codes" and not name.startswith("iptv_xtream_codes/"):
                raise RuntimeError("Unexpected package path: " + member.name)
            if member.isdev() or member.isfifo():
                raise RuntimeError("Unsupported special file: " + member.name)
            if member.issym() or member.islnk():
                target = member.linkname
                resolved = posixpath.normpath(posixpath.join(
                    posixpath.dirname(name) if member.issym() else "", target))
                if target.startswith("/") or not (resolved == "iptv_xtream_codes" or
                                                  resolved.startswith("iptv_xtream_codes/")):
                    raise RuntimeError("Unsafe archive link: " + member.name)
    run_quiet(["tar", "--no-same-owner", "--no-same-permissions", "-xzf",
               archive, "-C", staging])
    panel = os.path.join(staging, "iptv_xtream_codes")
    if not os.path.isdir(panel) or os.path.islink(panel):
        raise RuntimeError("Invalid installation package layout")
    service = os.path.join(panel, "xtreamcodes")
    if not validate_service(service):
        printc("Downloading XtreamCodes Service")
        # A trusted local copy beside install.py can be used on an isolated VPS.
        local_service = os.path.join(rPath, "xtreamcodes")
        if validate_service(local_service) and not os.path.lexists(service):
            shutil.copyfile(local_service, service)
        # Prefer the new repository. Preserve the original GitHub fallback.
        for url in (REPO_RAW + "xtreamcodes",
                    "https://github.com/xoceunder/Xtream-UI-install/raw/main/xtreamcodes"):
            if validate_service(service):
                break
            candidate = os.path.join(tmp, "service-download")
            try:
                download_file(url, candidate)
                if not validate_service(candidate):
                    continue
                if os.path.lexists(service):
                    if os.path.isdir(service) and not os.path.islink(service):
                        raise RuntimeError("Invalid service path in package")
                    os.unlink(service)
                shutil.copyfile(candidate, service)
                break
            except RuntimeError:
                continue
        if not validate_service(service):
            raise RuntimeError("Missing service: upload xtreamcodes to Bitbucket")
    os.chmod(service, 0o755)
    if rType == "MAIN" and not os.path.isfile(os.path.join(panel, "database.sql")):
        raise RuntimeError("MAIN package is missing database.sql")
    return panel


def install(rType="MAIN", staged=None):
    try:
        if staged is None:
            with tempfile.TemporaryDirectory(prefix="xc-ui-") as tmp:
                return install(rType, stage_software(rType, tmp))
        printc("Installing Software")
        if os.path.lexists(PANEL):
            raise RuntimeError("Existing installation: use REINSTALL")
        if os.path.islink(PANEL_HOME):
            raise RuntimeError("Unsafe installation home directory")
        os.makedirs(PANEL_HOME, exist_ok=True)
        shutil.move(staged, PANEL)
        return True
    except (OSError, RuntimeError, tarfile.TarError, subprocess.CalledProcessError) as exc:
        printc(str(exc), col.BRIGHT_RED)
        return False


def db_client():
    return shutil.which("mariadb") or shutil.which("mysql")


def db_query(sql):
    client = db_client()
    if not client:
        raise RuntimeError("Local MariaDB/MySQL client not found")
    result = subprocess.run([client, "--protocol=socket", "-u", "root",
                             "-N", "-B", "-e", sql], stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE)
    if result.returncode != 0:
        raise RuntimeError("Cannot access local database. Check MariaDB and root socket authentication.")
    return result.stdout.decode("utf-8", errors="replace").strip()


def local_db_exists():
    if not db_client():
        if os.path.exists("/var/lib/mysql/" + XC_DB):
            raise RuntimeError("Database files exist but SQL client is unavailable")
        return False
    return db_query("SELECT COUNT(*) FROM information_schema.SCHEMATA "
                    "WHERE SCHEMA_NAME='xtream_iptvpro';") == "1"


def mount_records():
    def decode(value):
        return re.sub(r"\\([0-7]{3})", lambda m: chr(int(m.group(1), 8)), value)
    records = []
    with open("/proc/self/mountinfo", encoding="utf-8") as handle:
        for line in handle:
            left, right = line.rstrip("\n").split(" - ", 1)
            target = decode(left.split()[4])
            fstype = right.split()[0]
            if target == PANEL or target.startswith(PANEL + "/"):
                records.append((target, fstype))
    return records


def check_mounts():
    # Never remove data on attached drives or arbitrary bind mounts.
    mounts = mount_records()
    for target, fstype in mounts:
        if target not in XC_MOUNTS or fstype != "tmpfs":
            raise RuntimeError("Unexpected mount: " + target + " (unmount manually)")
    return mounts


def panel_processes():
    """Find only the dedicated service account and panel executables."""
    try:
        uid = pwd.getpwnam("xtreamcodes").pw_uid
    except KeyError:
        uid = None
    result = []
    for pid in os.listdir("/proc"):
        if not pid.isdigit() or int(pid) in (1, os.getpid(), os.getppid()):
            continue
        try:
            proc = "/proc/" + pid
            executable = os.readlink(proc + "/exe").replace(" (deleted)", "")
            if (uid is not None and os.stat(proc).st_uid == uid) or executable.startswith(PANEL + "/"):
                result.append(int(pid))
        except (FileNotFoundError, ProcessLookupError, PermissionError):
            continue
    return result


def stop_panel():
    printc("Stopping XtreamCodes Services")
    active = subprocess.run(["systemctl", "is-active", "--quiet", XC_SERVICE],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if active.returncode == 0:
        run_quiet(["systemctl", "stop", XC_SERVICE])
    for sig in (signal.SIGTERM, signal.SIGKILL):
        for pid in panel_processes():
            try:
                os.kill(pid, sig)
            except ProcessLookupError:
                pass
        for _ in range(20):
            if not panel_processes():
                return
            time.sleep(0.25)
    raise RuntimeError("Some XtreamCodes processes are still running")


def remove_matching_lines(path, predicate, backup=None, sudoers=False):
    if not os.path.isfile(path):
        return
    with open(path, encoding="utf-8") as handle:
        original = handle.read()
    updated = "".join(line for line in original.splitlines(True) if not predicate(line))
    if updated == original:
        return
    if backup:
        shutil.copy2(path, os.path.join(backup, os.path.basename(path) + ".before"))
    if sudoers:
        fd, temp = tempfile.mkstemp(prefix="xc-ui-sudoers-", dir="/etc")
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as handle:
                handle.write(updated)
            os.chmod(temp, os.stat(path).st_mode & 0o777)
            run_quiet(["visudo", "-cf", temp])
            os.replace(temp, path)
        finally:
            if os.path.exists(temp):
                os.unlink(temp)
    else:
        # Keep the original file and ownership (hosts may be a bind mount).
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(updated)


def existing_panel():
    return os.path.lexists(PANEL) or os.path.lexists("/etc/init.d/xtreamcodes") or os.path.lexists("/etc/systemd/system/xtreamcodes.service")


def backup_panel(has_db):
    root = "/var/backups/xc-ui"
    if os.path.islink(root):
        raise RuntimeError("Unsafe backup directory")
    os.makedirs(root, mode=0o700, exist_ok=True)
    os.chmod(root, 0o700)
    backup = tempfile.mkdtemp(prefix=time.strftime("%Y%m%d-%H%M%S-"), dir=root)
    printc("Creating Backup")
    if os.path.isdir(PANEL):
        run_quiet(["tar", "--one-file-system", "-czf", os.path.join(backup, "panel.tar.gz"),
                   "-C", PANEL_HOME, "iptv_xtream_codes"])
    if has_db:
        dump = shutil.which("mariadb-dump") or shutil.which("mysqldump")
        if not dump:
            raise RuntimeError("Database backup program not found")
        with open(os.path.join(backup, XC_DB + ".sql"), "wb") as handle:
            subprocess.run([dump, "--protocol=socket", "-u", "root", "--single-transaction",
                            "--routines", "--triggers", "--events", "--databases", XC_DB],
                           stdout=handle, stderr=subprocess.DEVNULL, check=True)
    for path, name in (("/etc/init.d/xtreamcodes", "initd-xtreamcodes"),
                       ("/etc/systemd/system/xtreamcodes.service", "xtreamcodes.service")):
        if os.path.isfile(path):
            shutil.copy2(path, os.path.join(backup, name))
    printc("Backup: " + backup, col.BRIGHT_YELLOW)
    return backup


def clean_installation(rType, operation):
    """Remove only XC-UI files and the explicitly selected local MAIN database."""
    if os.path.islink(PANEL_HOME) or os.path.islink(PANEL):
        raise RuntimeError("Refusing to remove a symbolic-link installation")
    check_mounts()
    has_db = local_db_exists() if rType == "MAIN" else False
    if not (existing_panel() or has_db or mount_records()):
        printc("No existing installation found", col.BRIGHT_YELLOW)
        return True
    printc(operation + " will remove XC-UI files", col.BRIGHT_YELLOW)
    print("  Files: " + PANEL)
    if rType == "MAIN":
        print("  Local database: " + XC_DB + (" (DELETE)" if has_db else " (not found)"))
    else:
        print("  Load Balancer: all databases will be preserved.")
    print("  Ubuntu, MariaDB and other applications will be preserved.")
    answer = input("  Create a backup first? [Y/n]: ").strip().upper()
    if answer not in ("", "Y", "N"):
        printc("Operation cancelled", col.BRIGHT_YELLOW)
        return False
    make_backup = answer != "N"
    confirm = operation if make_backup else "DELETE"
    if not make_backup:
        printc("WARNING: no backup - deletion is permanent", col.BRIGHT_RED)
    if input("  Type " + confirm + " to confirm: ").strip().upper() != confirm:
        printc("Operation cancelled", col.BRIGHT_YELLOW)
        return False
    stop_panel()
    # Only volatile mounts created by XC-UI are unmounted. Do not force unmount.
    for target, _ in sorted(check_mounts(), key=lambda item: len(item[0]), reverse=True):
        run_quiet(["umount", target])
    if mount_records():
        raise RuntimeError("Installation still contains mounted filesystems")
    backup = backup_panel(has_db) if make_backup else None
    # The installer can mark GeoIP immutable. Clear flags only on this regular file.
    geoip = os.path.join(PANEL, "GeoLite2.mmdb")
    if os.path.isfile(geoip) and not os.path.islink(geoip):
        run_quiet(["chattr", "-ai", geoip])
    # Forget only known XC-UI service registrations and links.
    if os.path.lexists("/etc/init.d/xtreamcodes") or os.path.lexists("/etc/systemd/system/xtreamcodes.service"):
        subprocess.run(["systemctl", "disable", XC_SERVICE], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        run_quiet(["update-rc.d", "-f", "xtreamcodes", "remove"])
    for path in ("/etc/init.d/xtreamcodes", "/etc/systemd/system/xtreamcodes.service"):
        if os.path.lexists(path):
            os.unlink(path)
    for name in ("ffmpeg", "ffprobe"):
        path = "/usr/bin/" + name
        if os.path.islink(path) and os.path.realpath(path) == os.path.join(PANEL, "bin", name):
            os.unlink(path)
    remove_matching_lines("/etc/fstab", lambda line: len(line.split()) >= 3 and
                          not line.lstrip().startswith("#") and line.split()[0] == "tmpfs" and
                          line.split()[1] in XC_MOUNTS and line.split()[2] == "tmpfs", backup)
    remove_matching_lines("/etc/sudoers", lambda line: line.strip() == LEGACY_SUDO, backup, sudoers=True)
    remove_matching_lines("/etc/hosts", lambda line: line.strip() in (
        "127.0.0.1    api.xtream-codes.com",
        "127.0.0.1    downloads.xtream-codes.com",
        "127.0.0.1    xtream-codes.com"), backup)
    run_quiet(["systemctl", "daemon-reload"])
    if os.path.isdir(PANEL):
        if mount_records():
            raise RuntimeError("A filesystem was mounted during cleanup")
        printc("Removing Old Installation")
        shutil.rmtree(PANEL)
    if has_db:
        printc("Removing Local XC-UI Database")
        db_query("DROP DATABASE IF EXISTS xtream_iptvpro;")
        if local_db_exists():
            raise RuntimeError("Local XC-UI database still exists")
    printc("Clean removal completed")
    return True


def update(rType="MAIN"):
    if rType == "UPDATE":
        printc("Enter the link of release_xyz.zip file:", col.BRIGHT_RED)
        rlink = input('Example: https://bitbucket.org/xc-ui/xtream-ui-install/raw/main/release_22f.zip\n\nNow enter the link:\n\n')
    else:
        rlink = "https://bitbucket.org/xc-ui/xtream-ui-install/raw/main/release_22f.zip"
        printc("Downloading Software Update")  
    try:
        if os.path.lexists("/tmp/update.zip"):
            os.unlink("/tmp/update.zip")
        download_file(rlink, "/tmp/update.zip")
        with zipfile.ZipFile("/tmp/update.zip") as archive:
            if archive.testzip() is not None:
                raise RuntimeError("Invalid ZIP file")
    except (OSError, RuntimeError, zipfile.BadZipFile):
        printc("Invalid link or zip file is corrupted!", col.BRIGHT_RED)
        if os.path.isfile("/tmp/update.zip"):
            os.unlink("/tmp/update.zip")
        return False
    rURL = rlink
    printc("Installing Admin Panel")
    if os.path.exists("/tmp/update.zip"):
        try: is_ok = zipfile.ZipFile("/tmp/update.zip")
        except:
            printc("Invalid link or zip file is corrupted!", col.BRIGHT_RED)
            os.remove("/tmp/update.zip")
            return False
        printc("Updating Software")
        os.system('chattr -i /home/xtreamcodes/iptv_xtream_codes/GeoLite2.mmdb >/dev/null 2>&1 && rm -rf /home/xtreamcodes/iptv_xtream_codes/admin >/dev/null 2>&1 && rm -rf /home/xtreamcodes/iptv_xtream_codes/pytools >/dev/null 2>&1 && unzip /tmp/update.zip -d /tmp/update/ >/dev/null 2>&1 && cp -rf /tmp/update/XtreamUI-master/* /home/xtreamcodes/iptv_xtream_codes/ >/dev/null 2>&1 && rm -rf /tmp/update/XtreamUI-master >/dev/null 2>&1 && rm -rf /tmp/update >/dev/null 2>&1 && chown -R xtreamcodes:xtreamcodes /home/xtreamcodes/ >/dev/null 2>&1 && chmod +x /home/xtreamcodes/iptv_xtream_codes/permissions.sh >/dev/null 2>&1 && chattr +i /home/xtreamcodes/iptv_xtream_codes/GeoLite2.mmdb >/dev/null 2>&1')
        if not "sudo chmod 400 /home/xtreamcodes/iptv_xtream_codes/config" in open("/home/xtreamcodes/iptv_xtream_codes/permissions.sh").read(): os.system('echo "#!/bin/bash\nsudo chmod -R 777 /home/xtreamcodes 2>/dev/null\nsudo find /home/xtreamcodes/iptv_xtream_codes/admin/ -type f -exec chmod 644 {} \\; 2>/dev/null\nsudo find /home/xtreamcodes/iptv_xtream_codes/admin/ -type d -exec chmod 755 {} \\; 2>/dev/null\nsudo find /home/xtreamcodes/iptv_xtream_codes/wwwdir/ -type f -exec chmod 644 {} \\; 2>/dev/null\nsudo find /home/xtreamcodes/iptv_xtream_codes/wwwdir/ -type d -exec chmod 755 {} \\; 2>/dev/null\nsudo chmod +x /home/xtreamcodes/iptv_xtream_codes/nginx/sbin/nginx 2>/dev/null\nsudo chmod +x /home/xtreamcodes/iptv_xtream_codes/nginx_rtmp/sbin/nginx_rtmp 2>/dev/null\nsudo chmod 400 /home/xtreamcodes/iptv_xtream_codes/config 2>/dev/null" > /home/xtreamcodes/iptv_xtream_codes/permissions.sh')
        os.system("/home/xtreamcodes/iptv_xtream_codes/permissions.sh >/dev/null 2>&1")
        try: os.remove("/tmp/update.zip")
        except: pass
        return True
    printc("Failed to download installation file!", col.BRIGHT_RED)
    return False

def checked_shell(command):
    subprocess.run(command, shell=True, check=True)


def mysql(rUsername, rPassword, ssh_pwd):
    global rMySQLCnf
    encoded_ssh = base64.b64encode(base64.b64encode(ssh_pwd.encode('utf-8'))).decode('ascii')
    printc("Configuring MySQL")
    rCreate = True
    if os.path.exists("/etc/mysql/my.cnf"):
        if open("/etc/mysql/my.cnf", "r").read(14) == "# Xtream Codes": rCreate = False
    if rCreate:
        shutil.copy("/etc/mysql/my.cnf", "/etc/mysql/my.cnf.xc")
        rFile = open("/etc/mysql/my.cnf", "wb")
        rFile.write(rMySQLCnf)
        rFile.close()
        try:
            run_quiet(["systemctl", "restart", "mariadb"])
        except subprocess.CalledProcessError:
            printc("MariaDB restart failed", col.BRIGHT_RED)
            return False
    #printc("Enter MySQL Root Password:", col.BRIGHT_RED)
    for i in range(1):
        rMySQLRoot = "" #raw_input("  ")
        print(" ")
        if len(rMySQLRoot) > 0: rExtra = " -p%s" % rMySQLRoot
        else: rExtra = ""
        rDrop = True
        try:
            if rDrop:
                checked_shell('mariadb -u root%s -e "CREATE DATABASE xtream_iptvpro;" >/dev/null 2>&1' % rExtra)
                checked_shell('mariadb -u root%s -e "USE xtream_iptvpro; DROP USER IF EXISTS \'%s\'@\'%%\';" >/dev/null 2>&1' % (rExtra, rUsername))
                checked_shell("mariadb -u root%s xtream_iptvpro < /home/xtreamcodes/iptv_xtream_codes/database.sql >/dev/null 2>&1" % rExtra)
                checked_shell('mariadb -u root%s -e "USE xtream_iptvpro; UPDATE settings SET live_streaming_pass = \'%s\', unique_id = \'%s\', crypt_load_balancing = \'%s\';" >/dev/null 2>&1' % (rExtra, generate(20), generate(10), generate(20)))
                checked_shell('mariadb -u root%s -e "USE xtream_iptvpro; REPLACE INTO streaming_servers (id, server_name, domain_name, server_ip, vpn_ip, ssh_password, ssh_port, diff_time_main, http_broadcast_port, total_clients, system_os, network_interface, latency, status, enable_geoip, geoip_countries, last_check_ago, can_delete, server_hardware, total_services, persistent_connections, rtmp_port, geoip_type, isp_names, isp_type, enable_isp, boost_fpm, http_ports_add, network_guaranteed_speed, https_broadcast_port, https_ports_add, whitelist_ips, watchdog_data, timeshift_only) VALUES (1, \'Main Server\', \'\', \'%s\', \'\', \'%s\', \'22\', 0, 25461, 1000, \'%s\', \'eth0\', 0, 1, 0, \'\', 0, 0, \'{}\', 3, 0, 25462, \'low_priority\', \'\', \'low_priority\', 0, 1, \'\', 1000, 25463, \'\', \'[\"127.0.0.1\",\"\"]\', \'{}\', 0);" >/dev/null 2>&1' % (rExtra, getIP(), encoded_ssh, getVersion()))
                checked_shell('mariadb -u root%s -e "USE xtream_iptvpro; REPLACE INTO reg_users (id, username, password, email, member_group_id, verified, status) VALUES (1, \'admin\', \'\\$6\\$rounds=20000\\$xtreamcodes\\$XThC5OwfuS0YwS4ahiifzF14vkGbGsFF1w7ETL4sRRC5sOrAWCjWvQJDromZUQoQuwbAXAFdX3h3Cp3vqulpS0\', \'admin@website.com\', 1, 1, 1);" >/dev/null 2>&1'  % rExtra)
                checked_shell('mariadb -u root%s -e "CREATE USER \'%s\'@\'%%\' IDENTIFIED BY \'%s\'; GRANT ALL PRIVILEGES ON xtream_iptvpro.* TO \'%s\'@\'%%\' WITH GRANT OPTION; GRANT SELECT, LOCK TABLES ON *.* TO \'%s\'@\'%%\';FLUSH PRIVILEGES;" >/dev/null 2>&1' % (rExtra, rUsername, rPassword, rUsername, rUsername))
                checked_shell('mariadb -u root%s -e "USE xtream_iptvpro; CREATE TABLE IF NOT EXISTS dashboard_statistics (id int(11) NOT NULL AUTO_INCREMENT, type varchar(16) NOT NULL DEFAULT \'\', time int(16) NOT NULL DEFAULT \'0\', count int(16) NOT NULL DEFAULT \'0\', PRIMARY KEY (id)) ENGINE=InnoDB DEFAULT CHARSET=latin1; INSERT INTO dashboard_statistics (type, time, count) VALUES(\'conns\', UNIX_TIMESTAMP(), 0),(\'users\', UNIX_TIMESTAMP(), 0);\" >/dev/null 2>&1' % rExtra)
            try: os.remove("/home/xtreamcodes/iptv_xtream_codes/database.sql")
            except: pass
            return True
        except (OSError, subprocess.CalledProcessError):
            printc("Database initialization failed; use REINSTALL to retry", col.BRIGHT_RED)
    return False

def encrypt(rHost="127.0.0.1", rUsername="", rPassword="", rDatabase="xtream_iptvpro", rServerID=1, rPort=7999):
    printc("Encrypting...")
    try: os.remove("/home/xtreamcodes/iptv_xtream_codes/config")
    except: pass

    rf = open('/home/xtreamcodes/iptv_xtream_codes/config', 'wb')
    lestring=''.join(chr(ord(c)^ord(k)) for c,k in zip('{\"host\":\"%s\",\"db_user\":\"%s\",\"db_pass\":\"%s\",\"db_name\":\"%s\",\"server_id\":\"%d\", \"db_port\":\"%d\"}' % (rHost, rUsername, rPassword, rDatabase, rServerID, rPort), cycle('5709650b0d7806074842c6de575025b1')))
    rf.write(base64.b64encode(bytes(lestring, 'ascii')))
    rf.close()


def decrypt():
    rConfigPath = "/home/xtreamcodes/iptv_xtream_codes/config"
    try: return json.loads(''.join(chr(c^ord(k)) for c,k in zip(base64.b64decode(open(rConfigPath, 'rb').read()), cycle('5709650b0d7806074842c6de575025b1'))))
    except: return None

def configure():
    printc("Configuring System")
    if not "/home/xtreamcodes/iptv_xtream_codes/" in open("/etc/fstab").read():
        rFile = open("/etc/fstab", "a", encoding="utf-8")
        rFile.write("\ntmpfs /home/xtreamcodes/iptv_xtream_codes/streams tmpfs defaults,noatime,nosuid,nodev,noexec,mode=1777,size=90% 0 0\ntmpfs /home/xtreamcodes/iptv_xtream_codes/tmp tmpfs defaults,noatime,nosuid,nodev,noexec,mode=1777,size=2G 0 0\n")
        rFile.close()
    if not "xtreamcodes" in open("/etc/sudoers").read():
        os.system('echo "xtreamcodes ALL = (root) NOPASSWD: /sbin/iptables, /usr/bin/chattr, /usr/bin/python3, /usr/bin/python" >> /etc/sudoers')
    if os.path.exists("/etc/init.d/xtreamcodes"):
        os.remove("/etc/init.d/xtreamcodes")
    if not os.path.exists("/etc/init.d/xtreamcodes"):
        with io.open("/etc/init.d/xtreamcodes", "w", encoding="utf-8") as f:
            f.write(initd_script)
        os.system("sudo chmod +x /etc/init.d/xtreamcodes")
        os.system("sudo update-rc.d xtreamcodes defaults")
    printc("Service XtreamCodes installed in /etc/init.d/xtreamcodes")
    printc("Custom sysctl.conf - If you have your own custom sysctl.conf, type N or it will be overwritten. If you don't know what a sysctl configuration is, type Y as it will correctly set your TCP settings and open file limits.", col.BRIGHT_YELLOW)
    print(" ")
    while True:
        rAnswer = input("Overwrite sysctl configuration? Recommended! (Y / N): ")
        if rAnswer.upper() in ["Y", "N"]:
            break
    if rAnswer.upper() == "Y":
        try:
            os.system("sudo modprobe ip_conntrack")
        except:
            pass
        try:
            rFile = open("/etc/sysctl.conf", "w", encoding="utf-8")
            rFile.write(rSysCtl)
            rFile.close()
            os.system("sudo sysctl -p >/dev/null 2>&1")
            rFile = open("/home/xtreamcodes/iptv_xtream_codes/sysctl.on", "w")
            rFile.write("1")
            rFile.close()
        except:
            printc("Failed to write to sysctl file.", col.BRIGHT_RED)
    else:
        if os.path.exists("/home/xtreamcodes/iptv_xtream_codes/sysctl.on"):
            os.remove("/home/xtreamcodes/iptv_xtream_codes/sysctl.on")
    if not "DefaultLimitNOFILE=655350" in open("/etc/systemd/system.conf").read():
        os.system('sudo echo "\nDefaultLimitNOFILE=655350" >> "/etc/systemd/system.conf"')
        os.system('sudo echo "\nDefaultLimitNOFILE=655350" >> "/etc/systemd/user.conf"')
    if not os.path.exists(PANEL + "/tv_archive"):
        os.mkdir(PANEL + "/tv_archive")
    for name in ("ffmpeg", "ffprobe"):
        path = "/usr/bin/" + name
        if not os.path.lexists(path):
            os.symlink(os.path.join(PANEL, "bin", name), path)
    if not os.path.exists("/home/xtreamcodes/iptv_xtream_codes/GeoLite2.mmdb"): os.system('curl -fL -sS -A "Mozilla/5.0" "https://bitbucket.org/xc-ui/xtream-ui-install/raw/main/GeoLite2.mmdb" -o /home/xtreamcodes/iptv_xtream_codes/GeoLite2.mmdb >/dev/null 2>&1')
    if not os.path.exists("/home/xtreamcodes/iptv_xtream_codes/crons/pid_monitor.php"): os.system('curl -fL -sS -A "Mozilla/5.0" "https://bitbucket.org/xc-ui/xtream-ui-install/raw/main/pid_monitor.php" -o /home/xtreamcodes/iptv_xtream_codes/crons/pid_monitor.php >/dev/null 2>&1')
    os.system("chown xtreamcodes:xtreamcodes -R /home/xtreamcodes >/dev/null 2>&1")
    os.system("chmod -R 0777 /home/xtreamcodes >/dev/null 2>&1")
    os.system("chattr -ai /home/xtreamcodes/iptv_xtream_codes/GeoLite2.mmdb >/dev/null 2>&1")
    os.system("sudo chmod 0777 /home/xtreamcodes/iptv_xtream_codes/GeoLite2.mmdb >/dev/null 2>&1")
    if os.path.exists("/home/xtreamcodes/iptv_xtream_codes/start_services.sh"):
        os.remove("/home/xtreamcodes/iptv_xtream_codes/start_services.sh")
    os.system("sudo mount -a  >/dev/null 2>&1")
    os.system("chmod 0700 /home/xtreamcodes/iptv_xtream_codes/config >/dev/null 2>&1")
    os.system("sed -i 's|echo \"Xtream Codes Reborn\";|header(\"Location: https://www.google.com/\");|g' /home/xtreamcodes/iptv_xtream_codes/wwwdir/index.php")
    if not "api.xtream-codes.com" in open("/etc/hosts").read(): os.system('echo "127.0.0.1    api.xtream-codes.com" >> /etc/hosts')
    if not "downloads.xtream-codes.com" in open("/etc/hosts").read(): os.system('echo "127.0.0.1    downloads.xtream-codes.com" >> /etc/hosts')
    if not "xtream-codes.com" in open("/etc/hosts").read(): os.system('echo "127.0.0.1    xtream-codes.com" >> /etc/hosts')

def start(first=True):
    printc("Starting Xtream Codes" if first else "Restarting Xtream Codes")
    try:
        run_quiet(["systemctl", "start" if first else "restart", XC_SERVICE])
        return True
    except subprocess.CalledProcessError:
        printc("XtreamCodes service failed to start", col.BRIGHT_RED)
        return False


def modifyNginx():
    printc("Modifying Nginx")
    rPath = "/home/xtreamcodes/iptv_xtream_codes/nginx/conf/nginx.conf"
    rPrevData = open(rPath, "r").read()
    if not "listen 25500;" in rPrevData:
        shutil.copy(rPath, "%s.xc" % rPath)
        rData = "}".join(rPrevData.split("}")[:-1]) + "    server {\n        listen 25500;\n        index index.php index.html index.htm;\n        root /home/xtreamcodes/iptv_xtream_codes/admin/;\n\n        location ~ \\.php$ {\n			limit_req zone=one burst=8;\n            try_files $uri =404;\n			fastcgi_index index.php;\n			fastcgi_pass php;\n			include fastcgi_params;\n			fastcgi_buffering on;\n			fastcgi_buffers 96 32k;\n			fastcgi_buffer_size 32k;\n			fastcgi_max_temp_file_size 0;\n			fastcgi_keep_conn on;\n			fastcgi_param SCRIPT_FILENAME $document_root$fastcgi_script_name;\n			fastcgi_param SCRIPT_NAME $fastcgi_script_name;\n        }\n    }\n}"
        rFile = open(rPath, "w")
        rFile.write(rData)
        rFile.close()

if __name__ == "__main__":
    try: rVersion = os.popen('lsb_release -sr').read().strip()
    except: rVersion = None
    if not rVersion in rVersions:
        printc("Unsupported Operating System, Ubuntu %s" % rVersion, col.GREEN, 2)
        sys.exit(1)
    if rVersion == "20.04":
        libzip = "libzip5"
    elif rVersion == "18.04":
        libzip = "libzip4"
    else:
        libzip = "libzip5"
    index = rPackages.index("mariadb-server")
    rPackages.insert(index, libzip)
    rPackages = list(dict.fromkeys(rPackages))
    printc("XtreamUI 22f Ubuntu %s - Moded XoceUnder" % rVersion, col.GREEN, 2)
    print(" ")
    if os.geteuid() != 0:
        printc("Please run with sudo python3", col.BRIGHT_RED)
        sys.exit(1)
    rType = input("  Installation Type [MAIN, LB, UPDATE, REINSTALL, UNINSTALL]: ").strip().upper()
    print(" ")
    operation = rType
    reinstall = operation == "REINSTALL"
    if operation in ("REINSTALL", "UNINSTALL"):
        rType = input("  Server Type [MAIN, LB]: ").strip().upper()
        if rType not in ("MAIN", "LB"):
            printc("Invalid server type", col.BRIGHT_RED)
            sys.exit(1)
        if operation == "UNINSTALL":
            try:
                sys.exit(0 if clean_installation(rType, operation) else 1)
            except (OSError, RuntimeError, subprocess.CalledProcessError) as exc:
                printc("Removal stopped: " + str(exc), col.BRIGHT_RED)
                sys.exit(1)
    if rType in ("MAIN", "LB") and not reinstall:
        try:
            if existing_panel() or (rType == "MAIN" and local_db_exists()):
                printc("Installation exists. Select REINSTALL.", col.BRIGHT_YELLOW)
                sys.exit(1)
        except (OSError, RuntimeError) as exc:
            printc(str(exc), col.BRIGHT_RED)
            sys.exit(1)
    if rType.upper() in ["MAIN", "LB"]:
        if rType.upper() == "LB":
            rHost = input("  Main Server IP Address: ")
            rUsername = input("  MySQL Username: ")
            rPassword = getpass.getpass("  MySQL Password: ")
            try: rServerID = int(input("  Load Balancer Server ID: "))
            except: rServerID = -1
            print(" ")
        else:
            printc("To have a successful installation, you must add the root user password to configure the Main Server perfectly.", col.BRIGHT_YELLOW)
            print(" ")
            max_tries = 3
            tries = 0
            ssh_pwd = ""
            while tries < max_tries and not ssh_pwd.strip():
                ssh_pwd = getpass.getpass(" Root SSH Password: ").strip()
                if not ssh_pwd:
                    tries += 1
                    printc("Cannot be empty. Remaining attempts: %s" % (max_tries - tries), col.BRIGHT_YELLOW)
            if not ssh_pwd:
                printc("I did not enter a password. Aborting installation.", col.BRIGHT_RED)
                sys.exit(1)
            rHost = "127.0.0.1"
            rUsername = generate()
            rPassword = generate()
            rServerID = 1
        rDatabase = "xtream_iptvpro"
        rPort = 7999
        if len(rHost) > 0 and len(rPassword) > 0 and rServerID > -1:
            printc("Start installation? Y/N", col.BRIGHT_YELLOW)
            if input("  ").upper() == "Y":
                print(" ")
                try:
                    if reinstall:
                        # Download and verify before any removal.
                        with tempfile.TemporaryDirectory(prefix="xc-ui-") as tmp:
                            staged = stage_software(rType, tmp)
                            if not clean_installation(rType, operation):
                                sys.exit(1)
                            if not prepare(rType, reinstall=True) or not install(rType, staged):
                                sys.exit(1)
                    else:
                        if not prepare(rType) or not install(rType):
                            sys.exit(1)
                except (OSError, RuntimeError, tarfile.TarError, subprocess.CalledProcessError) as exc:
                    printc("Installation stopped: " + str(exc), col.BRIGHT_RED)
                    sys.exit(1)
                if rType.upper() == "MAIN":
                    if not mysql(rUsername, rPassword, ssh_pwd): sys.exit(1)
                encrypt(rHost, rUsername, rPassword, rDatabase, rServerID, rPort)
                configure()
                if rType.upper() == "MAIN": 
                    modifyNginx()
                    if not update(rType.upper()):
                        sys.exit(1)
                if not start(1):
                    sys.exit(1)
                printc("Installation completed!", col.GREEN, 2)
                if rType.upper() == "MAIN":
                    printc("Please store your MySQL password: %s" % rPassword, col.BRIGHT_YELLOW)
                    printc("Admin UI Wan IP: http://%s:25500" % getIP(), col.BRIGHT_YELLOW)
                    printc("Admin UI default login is admin/admin", col.BRIGHT_YELLOW)
                    printc("Your mysql credentials have been saved to:")
                    printc("Save Credentials is file to %s/credentials.txt" % rPath, col.BRIGHT_YELLOW)
                    rFile = open(rPath + "/credentials.txt", "w")
                    rFile.write("MySQL Username: %s\nMySQL Password: %s\n" % (rUsername, rPassword))
                    rFile.write("Admin UI Wan IP: http://%s:25500\n" % getIP())
                    rFile.write("Admin UI default login is admin/admin\n")
                    rFile.close()
            else: printc("Installation cancelled", col.BRIGHT_RED)
        else: printc("Invalid entries", col.BRIGHT_RED)
    elif rType.upper() == "UPDATE":
        if os.path.exists("/home/xtreamcodes/iptv_xtream_codes/wwwdir/api.php"):
            printc("Update Admin Panel? Y/N?", col.BRIGHT_YELLOW)
            if input("  ").upper() == "Y":
                if not update(rType.upper()): sys.exit(1)
                if not start(False):
                    sys.exit(1)
                printc("Installation completed!", col.GREEN, 2)
            else: printc("Install Xtream Codes Main first!", col.BRIGHT_RED)
    else: printc("Invalid installation type", col.BRIGHT_RED)
