# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-execa
Version:        10.2.1
Release:        %autorelease
Summary:        Process execution for humans
License:        MIT
URL:            sindresorhus/execa
VCS:            git:sindresorhus/execa.git
#!RemoteAsset:  sha256:b50ddb3d35858973ad74f46123a9505ee8b4230123e9cabaace97574b968f593
Source0:        https://registry.npmjs.org/execa/-/execa-10.2.1.tgz
Provides:       npm(execa) = 10.2.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@sindresorhus/merge-streams) = 4.0.0
BuildRequires:  npm(figures) = 6.1.0
BuildRequires:  npm(get-stream) = 9.0.1
BuildRequires:  npm(human-signals) = 8.0.1
BuildRequires:  npm(is-plain-obj) = 4.1.0
BuildRequires:  npm(is-stream) = 4.0.1
BuildRequires:  npm(npm-run-path) = 6.0.0
BuildRequires:  npm(pretty-ms) = 9.3.1
BuildRequires:  npm(signal-exit) = 4.1.0
BuildRequires:  npm(strip-final-newline) = 4.0.0
BuildRequires:  npm(which-command) = 0.1.0
BuildRequires:  npm(yoctocolors) = 2.2.0
Requires:       npm(@sindresorhus/merge-streams) = 4.0.0
Requires:       npm(figures) = 6.1.0
Requires:       npm(get-stream) = 9.0.1
Requires:       npm(human-signals) = 8.0.1
Requires:       npm(is-plain-obj) = 4.1.0
Requires:       npm(is-stream) = 4.0.1
Requires:       npm(npm-run-path) = 6.0.0
Requires:       npm(pretty-ms) = 9.3.1
Requires:       npm(signal-exit) = 4.1.0
Requires:       npm(strip-final-newline) = 4.0.0
Requires:       npm(which-command) = 0.1.0
Requires:       npm(yoctocolors) = 2.2.0

%description
Process execution for humans

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/execa/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/execa/package.json

%files
%{_prefix}/lib/node_modules/execa

%changelog
%autochangelog
