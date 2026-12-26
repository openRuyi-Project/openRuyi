# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-skill-filesystem
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Local filesystem skill provider for the DeepSeek Harness
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:40a9c7ea3da7b3562ddad538005963460de8b66c01c9d9cdd2bbbfc8ff0df93d
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-skill-filesystem/-/dsh-skill-filesystem-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-skill-filesystem) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-fs-exec-host) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-util-file-operations) = 0.3.0-rc.5
BuildRequires:  npm(chokidar) = 5.0.0
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(yaml) = 2.9.1
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-fs) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-home-paths) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-skill) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-fs-exec-host) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-util-file-operations) = 0.3.0-rc.5
Requires:       npm(chokidar) = 5.0.0
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(yaml) = 2.9.1
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-fs) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-home-paths) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-skill) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Local filesystem skill provider for the DeepSeek Harness

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-skill-filesystem/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-skill-filesystem/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-skill-filesystem

%changelog
%autochangelog
