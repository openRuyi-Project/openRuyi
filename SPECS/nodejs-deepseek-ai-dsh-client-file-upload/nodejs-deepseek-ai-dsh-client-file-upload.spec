# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-client-file-upload
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Agent-scoped browser file upload, streaming intake, and staged receipt service
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:5f9ac6dda25e87ebf49e2a150a6bbc32485efc28f41668c8baa6d84cf24151bb
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-client-file-upload/-/dsh-client-file-upload-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-client-file-upload) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/dsh-typert-protocol) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-brand) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Agent-scoped browser file upload, streaming intake, and staged receipt service

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-file-upload/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-file-upload/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-client-file-upload

%changelog
%autochangelog
