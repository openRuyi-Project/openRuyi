# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-is-stream
Version:        4.0.1
Release:        %autorelease
Summary:        Check if something is a Node.js stream
License:        MIT
URL:            sindresorhus/is-stream
VCS:            git:sindresorhus/is-stream.git
#!RemoteAsset:  sha256:efe9d878b4a6a919b002b65c4f44aa97f0b6354eb8881052d1a1614173ba7b10
Source0:        https://registry.npmjs.org/is-stream/-/is-stream-4.0.1.tgz
Provides:       npm(is-stream) = 4.0.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Check if something is a Node.js stream

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/is-stream/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/is-stream/package.json

%files
%{_prefix}/lib/node_modules/is-stream

%changelog
%autochangelog
