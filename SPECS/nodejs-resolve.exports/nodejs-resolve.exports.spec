# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-resolve.exports
Version:        2.0.4
Release:        %autorelease
Summary:        A tiny (952b), correct, general-purpose, and configurable "exports" and "imports" resolver without file-system reliance
License:        MIT
URL:            lukeed/resolve.exports
VCS:            git:lukeed/resolve.exports.git
#!RemoteAsset:  sha256:db5025d2585b99872de2e27843caa1ceed1600289128c80766c52c6948906cb1
Source0:        https://registry.npmjs.org/resolve.exports/-/resolve.exports-2.0.4.tgz
Provides:       npm(resolve.exports) = 2.0.4
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
A tiny (952b), correct, general-purpose, and configurable "exports" and "imports" resolver without file-system reliance

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/resolve.exports/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/resolve.exports/package.json

%files
%{_prefix}/lib/node_modules/resolve.exports

%changelog
%autochangelog
