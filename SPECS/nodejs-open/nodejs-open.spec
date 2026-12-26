# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-open
Version:        11.0.4
Release:        %autorelease
Summary:        Open stuff like URLs, files, executables. Cross-platform.
License:        MIT
URL:            sindresorhus/open
VCS:            git:sindresorhus/open.git
#!RemoteAsset:  sha256:7e47b0448d601847f6be72b707725200862e7f97931c79be3d7afdb62a966ba8
Source0:        https://registry.npmjs.org/open/-/open-11.0.4.tgz
Provides:       npm(open) = 11.0.4
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(default-browser) = 5.5.1
BuildRequires:  npm(define-lazy-prop) = 3.0.0
BuildRequires:  npm(is-in-ssh) = 1.0.0
BuildRequires:  npm(is-inside-container) = 1.0.0
BuildRequires:  npm(powershell-utils) = 0.2.1
BuildRequires:  npm(wsl-utils) = 1.0.1
Requires:       npm(default-browser) = 5.5.1
Requires:       npm(define-lazy-prop) = 3.0.0
Requires:       npm(is-in-ssh) = 1.0.0
Requires:       npm(is-inside-container) = 1.0.0
Requires:       npm(powershell-utils) = 0.2.1
Requires:       npm(wsl-utils) = 1.0.1

%description
Open stuff like URLs, files, executables. Cross-platform.

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/open/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/open/package.json

%files
%{_prefix}/lib/node_modules/open

%changelog
%autochangelog
