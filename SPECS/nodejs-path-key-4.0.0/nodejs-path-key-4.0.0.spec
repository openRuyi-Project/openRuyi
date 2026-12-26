# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-path-key-4.0.0
Version:        4.0.0
Release:        %autorelease
Summary:        Get the PATH environment variable key cross-platform
License:        MIT
URL:            sindresorhus/path-key
VCS:            git:sindresorhus/path-key.git
#!RemoteAsset:  sha256:679cfbe696b4092d6628e0ed8f52a7cbb20630663bcdce62b21bd4fa461707bb
Source0:        https://registry.npmjs.org/path-key/-/path-key-4.0.0.tgz
Provides:       npm(path-key) = 4.0.0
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
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/path-key-4.0.0/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/path-key-4.0.0/package.json

%files
%{_prefix}/lib/node_modules/path-key-4.0.0

%changelog
%autochangelog
