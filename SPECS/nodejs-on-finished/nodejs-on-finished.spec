# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-on-finished
Version:        2.4.2
Release:        %autorelease
Summary:        Execute a callback when a request closes, finishes, or errors
License:        MIT
URL:            jshttp/on-finished
VCS:            git:jshttp/on-finished.git
#!RemoteAsset:  sha256:029130826fc81451ed3dea70639022223928152fd8e80a8f5df2ae2f670cb019
Source0:        https://registry.npmjs.org/on-finished/-/on-finished-2.4.2.tgz
Provides:       npm(on-finished) = 2.4.2
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(ee-first) = 1.1.1
Requires:       npm(ee-first) = 1.1.1

%description
Execute a callback when a request closes, finishes, or errors

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/on-finished/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/on-finished/package.json

%files
%{_prefix}/lib/node_modules/on-finished

%changelog
%autochangelog
