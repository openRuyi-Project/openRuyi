# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-path-key-3.1.1
Version:        3.1.1
Release:        %autorelease
Summary:        Get the PATH environment variable key cross-platform
License:        MIT
URL:            sindresorhus/path-key
VCS:            git:sindresorhus/path-key.git
#!RemoteAsset:  sha256:951d661a68a2f7bda3991fc2b5d535a34018570dbf6693ef4857c2d4bd82ce29
Source0:        https://registry.npmjs.org/path-key/-/path-key-3.1.1.tgz
Provides:       npm(path-key) = 3.1.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Get the PATH environment variable key cross-platform

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/path-key-3.1.1/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/path-key-3.1.1/package.json

%files
%{_prefix}/lib/node_modules/path-key-3.1.1

%changelog
%autochangelog
