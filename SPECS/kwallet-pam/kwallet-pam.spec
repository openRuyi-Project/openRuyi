# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: jingyupu <pujingyu@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define kf6_version 6.18.0

Name:           kwallet-pam
Version:        6.8.2
Release:        %autorelease
Summary:        PAM module for KWallet
License:        LGPL-2.1-or-later
URL:            https://www.kde.org
VCS:            git:https://invent.kde.org/plasma/kwallet-pam.git
#!RemoteAsset:  sha256:edfd0e652b36bae9115642165911c71ffbc13aa248ebff51185fcf0ff8f84756
Source0:        https://invent.kde.org/plasma/%{name}/-/archive/v%{version}/%{name}-v%{version}.tar.gz
BuildSystem:    cmake

BuildOption(conf):  -DBUILD_TESTING=OFF

BuildRequires:  cmake >= 3.16
BuildRequires:  kf6-extra-cmake-modules >= %{kf6_version}
BuildRequires:  systemd-rpm-macros
BuildRequires:  socat
BuildRequires:  pkgconfig(libgcrypt)
BuildRequires:  pkgconfig(pam)
BuildRequires:  cmake(KF6Wallet) >= %{kf6_version}

Requires:       socat
Requires:       kwalletd6 >= %{kf6_version}

Provides:       pam-kwallet = %{version}-%{release}

%description
This package contains a PAM module that unlocks the KWallet wallet of the
user automatically with the login password.

%post
%systemd_user_post plasma-kwallet-pam.service

%preun
%systemd_user_preun plasma-kwallet-pam.service

%postun
%systemd_user_postun plasma-kwallet-pam.service

%files
%doc README.txt
%license LICENSES/*
%{_sysconfdir}/xdg/autostart/pam_kwallet_init.desktop
%{_libdir}/security/pam_kwallet5.so
%{_libexecdir}/pam_kwallet_init
%{_userunitdir}/plasma-kwallet-pam.service

%changelog
%autochangelog
