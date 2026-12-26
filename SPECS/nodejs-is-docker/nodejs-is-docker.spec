# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-is-docker
Version:        3.0.0
Release:        %autorelease
Summary:        Check if the process is running inside a Docker container
License:        MIT
URL:            sindresorhus/is-docker
VCS:            git:sindresorhus/is-docker.git
#!RemoteAsset:  sha256:20be97ceaf9ac796c97fb1ce9eca08c3f2387ee369674d89a8f8289a9d90d8d8
Source0:        https://registry.npmjs.org/is-docker/-/is-docker-3.0.0.tgz
Provides:       npm(is-docker) = 3.0.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Check if the process is running inside a Docker container

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/is-docker/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/is-docker/package.json

%files
%{_prefix}/lib/node_modules/is-docker

%changelog
%autochangelog
