# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-fs-exec-host
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Filesystem operations of a registered execution host for DeepSeek Harness — the ctx.fs rules applied where the file lives
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:f3c6601f3f9d33b9277bb6b3bfdbc6e9f889e495f2024ace5ac070630f7c2a5a
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-fs-exec-host/-/dsh-fs-exec-host-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-fs-exec-host) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-util-file-operations) = 0.3.0-rc.5
BuildRequires:  npm(zod) = 4.6.6
BuildRequires:  npm(@deepseek-ai/dsh-fs) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-util-file-operations) = 0.3.0-rc.5
Requires:       npm(zod) = 4.6.6
Requires:       npm(@deepseek-ai/dsh-fs) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Filesystem operations of a registered execution host for DeepSeek Harness — the ctx.fs rules applied where the file lives

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-fs-exec-host/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-fs-exec-host/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-fs-exec-host

%changelog
%autochangelog
