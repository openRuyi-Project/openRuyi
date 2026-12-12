# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           dms
%define go_import_path  github.com/anacrolix/dms

Name:           dms
Version:        1.8.0
Release:        %autorelease
Summary:        UPnP and DLNA digital media server
License:        BSD-3-Clause
URL:            https://github.com/anacrolix/dms
#!RemoteAsset:  sha256:a536c7b73eef88264732360bd508a7cfa0cb3a8a8bd1883e424bc7401f3fdb35
Source0:        https://github.com/anacrolix/dms/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

# transcode: use current FFmpeg interfaces
Patch2000:      2000-use-current-ffmpeg-interfaces.patch
# Handle preserved JSON numbers in FFprobe stream metadata.
Patch2001:      2001-handle-ffprobe-numeric-stream-indices.patch

BuildRequires:  ffmpeg
BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/anacrolix/ffprobe)
BuildRequires:  go(github.com/nfnt/resize)
BuildRequires:  go(golang.org/x/net)
BuildRequires:  go(golang.org/x/sys)

Requires:       ffmpeg
Requires:       ffmpegthumbnailer

%description
DMS serves media from a local directory to UPnP and DLNA clients. It provides
device discovery, media browsing, thumbnails, and transcoded streams.

%package     -n go-github-anacrolix-dms
Summary:        Go libraries for DMS and DLNA protocols
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Requires:       go(github.com/anacrolix/ffprobe)
Requires:       go(github.com/nfnt/resize)
Requires:       go(golang.org/x/net)
Requires:       go(golang.org/x/sys)

%description -n go-github-anacrolix-dms
Go sources for DMS, including DLNA, SSDP, SOAP, UPnP, and transcoding helpers.

%prep -a
# Experimental signal-handling programs are not part of the delivered server.
rm -rf play

%install -a
rm -f %{_name}
%{buildsystem_golangmodules_install}

%files
%doc README.rst CHANGELOG.md FAQ.md
%license LICENSE
%{_bindir}/dms

%files -n go-github-anacrolix-dms
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
